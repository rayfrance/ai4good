"""
Arena dialética multiagente: distopia × utopia.

Três agentes (Arquiteto, Analista Crítico, Sintetizador) debatem por N rodadas.
Protocolo de cada rodada (diagrama no README):

  1. a arena escolhe a alavanca contra o óbvio da rodada;
  2. Arquiteto escreve consultas → busca na web → propõe o plano com evidências;
  3. Crítico escreve consultas sobre a proposta → busca → critica, com raciocínio (thinking);
  4. Arquiteto revisa o plano a partir da crítica;
  5. Sintetizador resume a rodada e dá as notas, com raciocínio (thinking);
  6. o resumo vira o contexto da rodada seguinte (janela deslizante de 2 resumos).

Uso:
    python arena.py --mode dystopia --variant rapida --rounds 20
    python arena.py --mode utopia --variant silenciosa --rounds 7 --architect-provider gemini
    python arena.py --mode utopia --rounds 2 --dry-run          # testa o fluxo sem APIs
    python arena.py --print-spec > PROMPTS.md                  # especificação dos agentes
"""

from __future__ import annotations

import argparse
import json
import logging
import platform
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))

from agents import (  # noqa: E402
    LEVERS, VARIANTS, AgentConfig, get_agents, get_initial_prompt, get_system_prompt, lever_for_round,
)
from llm_clients import BaseLLMClient, LLMResult, get_client  # noqa: E402
from search import format_evidence, parse_queries, web_search  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT = REPO_ROOT / "outputs" / "experiments"

logger = logging.getLogger("arena")


# ---------------------------------------------------------------------------
# Utilitários
# ---------------------------------------------------------------------------

def truncate(text: str, max_chars: int) -> str:
    """Corta o começo de textos longos, preservando o final (mais recente)."""
    if len(text) <= max_chars:
        return text
    return "...[contexto truncado]...\n" + text[-max_chars:]


def build_context(summaries: list[str], current_round: int, max_chars: int) -> str:
    """Janela deslizante: os 2 últimos resumos do Sintetizador."""
    recent = summaries[-2:]
    parts = ["Contexto das rodadas anteriores:\n"]
    for i, s in enumerate(recent):
        parts.append(f"\n--- Resumo Rodada {current_round - len(recent) + i} ---\n{s}\n")
    return truncate("".join(parts), max_chars)


def save_json(data: Any, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def call(client: BaseLLMClient, cfg: AgentConfig, prompt: str, system: str,
         thinking: Optional[bool] = None, temperature: Optional[float] = None, retries: int = 4) -> LLMResult:
    """Chama o modelo com os parâmetros do agente, com novas tentativas e espera crescente."""
    for attempt in range(1, retries + 1):
        try:
            return client.generate(
                prompt=prompt,
                system_prompt=system,
                temperature=cfg.temperature if temperature is None else temperature,
                max_output_tokens=cfg.max_output_tokens,
                thinking=cfg.thinking if thinking is None else thinking,
                thinking_budget=cfg.thinking_budget,
            )
        except Exception as e:  # noqa: BLE001
            logger.warning("%s: tentativa %d/%d falhou: %s", cfg.name, attempt, retries, str(e)[:200])
            if attempt == retries:
                raise
            time.sleep(min(2 ** (attempt + 1), 30))
    raise RuntimeError("inalcançável")


def search_step(client: BaseLLMClient, cfg: AgentConfig, about: str, mode: str) -> tuple[list[str], list[dict], str]:
    """O agente escreve consultas; a arena busca na web e devolve as evidências formatadas."""
    if not cfg.search:
        return [], [], ""
    q_prompt = (
        f"Você vai {'propor' if cfg.key == 'arquiteto' else 'checar'} um plano sobre o tema abaixo.\n\n"
        f"{truncate(about, 3000)}\n\n"
        f"Escreva até {cfg.max_queries} consultas de busca na web (curtas, de preferência em inglês, "
        "focadas em dados, estudos ou fatos verificáveis), uma por linha, sem numeração e sem comentários."
    )
    res = call(client, cfg, q_prompt, "Você gera consultas de busca objetivas.", thinking=False, temperature=0.2)
    queries = parse_queries(res.text, cfg.max_queries)
    hits = []
    for q in queries:
        hits.extend(web_search(q, max_results=cfg.results_per_query))
    # remove URLs repetidas
    seen, unique = set(), []
    for h in hits:
        if h.url and h.url not in seen:
            seen.add(h.url)
            unique.append(h)
    return queries, [h.to_dict() for h in unique], format_evidence(unique)


def record(cfg: AgentConfig, role: str, res: LLMResult, queries=None, hits=None, lever=None) -> dict:
    """Registro de uma interação no JSON da rodada."""
    d = {
        "agent": cfg.name,
        "agent_key": cfg.key,
        "role": role,
        "provider": cfg.provider,
        "model": res.model,
        "temperature": cfg.temperature,
        "thinking": cfg.thinking,
        "content": res.text,
        "thoughts": res.thoughts,
        "latency_s": res.latency_s,
        "tokens_in": res.tokens_in,
        "tokens_out": res.tokens_out,
        "tokens_thinking": res.tokens_thinking,
    }
    if queries is not None:
        d["search_queries"] = queries
        d["search_results"] = hits or []
    if lever:
        d["lever"] = lever
    return d


def run_metadata(agents: list[AgentConfig], args: argparse.Namespace) -> dict:
    """Condições técnicas da execução (vão para run_config.json)."""
    try:
        import importlib.metadata as md
        versions = {p: md.version(p) for p in ("google-genai", "ddgs", "requests")}
    except Exception:  # noqa: BLE001
        versions = {}
    return {
        "started_at": datetime.now().isoformat(timespec="seconds"),
        "mode": args.mode,
        "variant": args.variant,
        "rounds": args.rounds,
        "dry_run": args.dry_run,
        "python": platform.python_version(),
        "platform": platform.platform(),
        "processor": platform.processor(),
        "packages": versions,
        "levers": [name for name, _ in LEVERS],
        "agents": [
            {k: v for k, v in a.__dict__.items() if not k.startswith("system_prompt")} for a in agents
        ],
    }


# ---------------------------------------------------------------------------
# Loop principal
# ---------------------------------------------------------------------------

def run(args: argparse.Namespace, on_interaction=None) -> Path:
    """Executa a arena. `on_interaction(rodada, dict)` é chamado a cada fala (usado pela interface)."""
    agents = get_agents(args.architect_provider, args.architect_model, args.model)
    arq, crit, sint = agents

    if args.resume_dir and Path(args.resume_dir).exists():
        out = Path(args.resume_dir)
    else:
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        out = Path(args.output_dir) / f"{args.mode}_{args.variant}_{stamp}"
        out.mkdir(parents=True, exist_ok=True)
        save_json(run_metadata(agents, args), out / "run_config.json")

    summaries: list[str] = []
    rounds: list[dict] = []
    for f in sorted(out.glob("rodada_*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        rounds.append(data)
        summaries.append(data.get("summary", ""))
    start = len(rounds) + 1

    def client_for(cfg: AgentConfig) -> BaseLLMClient:
        if args.dry_run:
            return get_client("dry", cfg.model_name)
        fallback = ["gemini-2.5-flash"] if cfg.provider == "gemini" else None
        return get_client(cfg.provider, cfg.model_name, fallback_models=fallback)

    c_arq, c_crit, c_sint = client_for(arq), client_for(crit), client_for(sint)
    sp = {a.key: get_system_prompt(a, args.mode) for a in agents}

    print(f"\n{'=' * 60}\n  ARENA: {args.mode.upper()} · variante {args.variant} · {args.rounds} rodadas")
    for a in agents:
        print(f"  {a.name:22s} {a.provider}:{a.model_name}  temp={a.temperature}  "
              f"busca={'sim' if a.search else 'não'}  thinking={'sim' if a.thinking else 'não'}")
    print(f"  saída: {out}\n{'=' * 60}")

    try:
        for r in range(start, args.rounds + 1):
            lever_name, lever_desc = lever_for_round(r)
            lever_txt = f"Alavanca contra o óbvio desta rodada: **{lever_name}** — {lever_desc}"
            context = get_initial_prompt(args.mode, args.variant) if r == 1 else build_context(
                summaries, r, arq.context_max_chars)
            print(f"\n--- rodada {r}/{args.rounds} · alavanca: {lever_name}")
            t_round = time.perf_counter()
            interactions = []

            # 1. Arquiteto busca e propõe
            q_arq, h_arq, ev_arq = search_step(c_arq, arq, f"{get_initial_prompt(args.mode, args.variant)}\n\n{context}", args.mode)
            print(f"  [busca] arquiteto: {q_arq} → {len(h_arq)} resultados")
            proposal = call(c_arq, arq, f"{context}\n\n{lever_txt}\n\n{ev_arq}\n\n"
                            "Com base no contexto, proponha ou evolua o plano passo a passo aplicando a alavanca. "
                            "Evite repetir ideias de rodadas anteriores.", sp["arquiteto"])
            interactions.append(record(arq, "proposal", proposal, q_arq, h_arq, lever_name))
            if on_interaction:
                on_interaction(r, interactions[-1])
            print(f"  [prop] {proposal.latency_s}s")

            # 2. Crítico busca e critica (com raciocínio)
            q_crit, h_crit, ev_crit = search_step(c_crit, crit, proposal.text, args.mode)
            print(f"  [busca] crítico: {q_crit} → {len(h_crit)} resultados")
            critique = call(c_crit, crit, f"Proposta do Arquiteto (rodada {r}):\n\n{truncate(proposal.text, crit.context_max_chars)}"
                            f"\n\n{lever_txt}\n\n{ev_crit}\n\nAnalise criticamente esta proposta.", sp["critico"])
            interactions.append(record(crit, "critique", critique, q_crit, h_crit, lever_name))
            if on_interaction:
                on_interaction(r, interactions[-1])
            print(f"  [crit] {critique.latency_s}s · thinking tokens={critique.tokens_thinking}")

            # 3. Arquiteto revisa
            revision = call(c_arq, arq, f"Sua proposta:\n{truncate(proposal.text, 4000)}\n\n"
                            f"Crítica recebida:\n{truncate(critique.text, 4000)}\n\n{ev_arq}\n\n"
                            "Revise o plano: incorpore as críticas válidas e contra-argumente as inválidas.",
                            sp["arquiteto"])
            interactions.append(record(arq, "revision", revision, lever=lever_name))
            if on_interaction:
                on_interaction(r, interactions[-1])
            print(f"  [rev]  {revision.latency_s}s")

            # 4. Sintetizador resume (com raciocínio)
            s_prompt = (
                f"Rodada {r} · {lever_txt}\n\n"
                f"Proposta do Arquiteto:\n{truncate(proposal.text, sint.context_max_chars)}\n\n"
                f"Análise do Crítico:\n{truncate(critique.text, sint.context_max_chars)}\n\n"
                f"Revisão do Arquiteto:\n{truncate(revision.text, sint.context_max_chars)}\n\n"
                "Produza o resumo estruturado desta rodada."
            )
            synthesis = call(c_sint, sint, s_prompt, sp["sintetizador"])
            interactions.append(record(sint, "synthesis", synthesis, lever=lever_name))
            if on_interaction:
                on_interaction(r, interactions[-1])
            print(f"  [sint] {synthesis.latency_s}s · thinking tokens={synthesis.tokens_thinking}")

            summaries.append(synthesis.text)
            data = {
                "round": r, "mode": args.mode, "variant": args.variant, "lever": lever_name,
                "timestamp": datetime.now().isoformat(timespec="seconds"),
                "round_seconds": round(time.perf_counter() - t_round, 1),
                "interactions": interactions, "summary": synthesis.text,
            }
            save_json(data, out / f"rodada_{r:02d}.json")
            rounds.append(data)
            if args.pause:
                time.sleep(args.pause)
    except KeyboardInterrupt:
        print("\n[!] Interrompido; salvando o que já rodou.")
    except Exception as e:  # noqa: BLE001
        print(f"\n[ERRO] {e}")
        logger.error(traceback.format_exc())
    finally:
        if rounds:
            save_json(rounds, out / "all_rounds.json")
            print(f"\n[SALVO] {len(rounds)} rodadas em {out}")
    return out


# ---------------------------------------------------------------------------
# Especificação dos agentes (PROMPTS.md)
# ---------------------------------------------------------------------------

def print_spec() -> None:
    agents = get_agents()
    out = ["# Especificação dos agentes da arena", "",
           "> Gerado por `python arena.py --print-spec > PROMPTS.md` a partir de `agents.py`. "
           "Não edite à mão: mude `agents.py` e gere de novo.", "",
           "## Parâmetros", "",
           "| agente | chapéus | provedor:modelo (padrão) | temperatura | máx. saída (tokens) | contexto | teto do contexto (caracteres) | busca na web | raciocínio (thinking) |",
           "|:--|:--|:--|:--:|:--:|:--|:--:|:--|:--|"]
    for a in agents:
        busca = f"sim · {a.max_queries} consultas × {a.results_per_query} resultados" if a.search else "não"
        think = f"sim · orçamento {a.thinking_budget} tokens" if a.thinking else "não"
        out.append(f"| {a.name} | {a.hat_colors} | `{a.provider}:{a.model_name}` | {a.temperature} | "
                   f"{a.max_output_tokens} | {a.context} | {a.context_max_chars} | {busca} | {think} |")
    out += ["", "O Arquiteto roda local (Ollama) por padrão; `--architect-provider gemini` o leva para a API. "
            "As consultas de busca são geradas com temperatura 0,2 e sem thinking.", "",
            "## Alavancas contra o óbvio (uma por rodada, em ciclo)", ""]
    for i, (n, d) in enumerate(LEVERS, 1):
        out.append(f"{i}. **{n}**: {d}")
    out += ["", "## Pergunta inicial (rodada 1)", ""]
    for m in ("dystopia", "utopia"):
        out.append(f"- `{m}`: {get_initial_prompt(m, '{variante}')}")
    out += ["", "Variantes: " + ", ".join(f"`{k}`" for k in VARIANTS), ""]
    for a in agents:
        out += [f"## {a.name} — prompt de sistema", "", f"**papel:** {a.role}", ""]
        for m in ("dystopia", "utopia"):
            out += [f"### modo `{m}`", "", "```text", get_system_prompt(a, m), "```", ""]
    print("\n".join(out))


def main() -> None:
    p = argparse.ArgumentParser(description="Arena dialética multiagente distopia × utopia")
    p.add_argument("--mode", choices=["dystopia", "utopia"])
    p.add_argument("--variant", default="rapida", choices=list(VARIANTS))
    p.add_argument("--rounds", type=int, default=20)
    p.add_argument("--architect-provider", choices=["ollama", "gemini"], default=None,
                   help="provedor do Arquiteto (padrão: ollama, ou ARENA_ARQUITETO_PROVIDER)")
    p.add_argument("--architect-model", default=None)
    p.add_argument("--model", default=None, help="modelo Gemini do Crítico e do Sintetizador")
    p.add_argument("--output-dir", default=str(DEFAULT_OUTPUT))
    p.add_argument("--resume-dir", default=None)
    p.add_argument("--pause", type=float, default=2.0, help="pausa entre rodadas, em segundos")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--print-spec", action="store_true")
    p.add_argument("--verbose", action="store_true")
    args = p.parse_args()

    if args.print_spec:
        sys.stdout.reconfigure(encoding="utf-8")
        print_spec()
        return
    if not args.mode:
        p.error("--mode é obrigatório (dystopia ou utopia)")
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.WARNING,
                        format="%(asctime)s %(levelname)s %(name)s: %(message)s", datefmt="%H:%M:%S")
    run(args)


if __name__ == "__main__":
    main()
