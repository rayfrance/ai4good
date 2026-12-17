"""
Analisa todas as execuções da arena em `outputs/experiments/` e gera:
- `code/arena/resultados/resumo_execucoes.json`
- `code/arena/resultados/resumo_execucoes.md`
- `article/fig_arena_evolucao.png`
- `article/fig_arena_metricas.png`

Todo número usado em `article/report-arena.tex` sai deste script.
"""

from __future__ import annotations

import json
import re
import statistics
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
EXP_DIR = REPO_ROOT / "outputs" / "experiments"
OUT_DIR = Path(__file__).resolve().parent / "resultados"
ARTICLE_DIR = REPO_ROOT / "article"

# Referência de preço pago Gemini Flash-Lite (Google AI Studio, dez/2026)
# Usada apenas como estimativa comparativa; as execuções reais usaram cota gratuita + Ollama local.
PRICE_IN_PER_1M_USD = 0.10
PRICE_OUT_PER_1M_USD = 0.40
BRL_PER_USD = 5.80

CRITERIA_LABELS = {
    "a": "Lógica",
    "b": "Dados",
    "c": "Especialistas",
    "d": "Fontes",
    "e": "Robustez",
    "f": "Criatividade",
}

RE_CRIT_CREAT = re.compile(r"criatividade\s*[:\*\s]*(\d+(?:[.,]\d+)?)\s*/\s*10", re.I)
RE_CRIT_PLAUS = re.compile(r"plausibilidade\s*[:\*\s]*(\d+(?:[.,]\d+)?)\s*/\s*10", re.I)
RE_SYNTH_CRIT = re.compile(
    r"\(([a-f])\)\s*[^\n]{0,90}?(?:\?|:)\s*[\*\s]*(\d+(?:[.,]\d+)?)\s*/\s*10", re.I
)
RE_NOTA_GERAL = re.compile(r"nota\s+geral\s*[:\*\s]*(\d+(?:[.,]\d+)?)\s*/\s*10", re.I)


def _to_float(s: str) -> float:
    return float(s.replace(",", "."))


def classify_regime(run_dir: Path, rounds: list[dict]) -> str:
    """Classifica o regime experimental a partir da estrutura salva."""
    if (run_dir / "run_config.json").exists():
        return "v3-instrumentado"
    for r in rounds:
        for it in r.get("interactions", []):
            if "search_queries" in it or "thoughts" in it or it.get("tokens_in") is not None:
                return "v3-instrumentado"
            m = it.get("model", "").lower()
            if "qwen" in m or "llama" in m:
                return "v2-hibrido-local"
    return "v1-remoto"


def parse_round_scores(round_data: dict) -> dict[str, Any]:
    """Extrai notas do Analista Crítico e do Sintetizador de uma rodada."""
    crit_text = "\n".join(
        it.get("content", "")
        for it in round_data.get("interactions", [])
        if it.get("role") == "critique"
    )
    summary = round_data.get("summary", "")

    mc = RE_CRIT_CREAT.search(crit_text)
    mp = RE_CRIT_PLAUS.search(crit_text)
    crit_creat = _to_float(mc.group(1)) if mc else None
    crit_plaus = _to_float(mp.group(1)) if mp else None

    synth_map: dict[str, float] = {}
    for k, val in RE_SYNTH_CRIT.findall(summary):
        synth_map[k.lower()] = _to_float(val)
    synth_mean = round(statistics.mean(synth_map.values()), 2) if synth_map else None

    mg = RE_NOTA_GERAL.search(summary)
    nota_geral = _to_float(mg.group(1)) if mg else None

    return {
        "crit_creativity": crit_creat,
        "crit_plausibility": crit_plaus,
        "synth_criteria": synth_map,
        "synth_mean": synth_mean,
        "nota_geral": nota_geral,
    }


def analyze_run(run_dir: Path) -> Optional[dict[str, Any]]:
    """Computa métricas operacionais, textuais e de qualidade para uma execução."""
    files = sorted(run_dir.glob("rodada_*.json"))
    if not files:
        return None
    rounds = [json.loads(f.read_text(encoding="utf-8")) for f in files]
    regime = classify_regime(run_dir, rounds)
    r0 = rounds[0]
    mode = r0.get("mode", "unknown")
    variant = r0.get("variant", "unknown")

    models = sorted({it.get("model", "") for r in rounds for it in r.get("interactions", []) if it.get("model")})
    all_interactions = [it for r in rounds for it in r.get("interactions", [])]

    # Duração total e por rodada
    round_secs = [r["round_seconds"] for r in rounds if r.get("round_seconds") is not None]
    timestamps = []
    for r in rounds:
        ts = r.get("timestamp")
        if ts:
            try:
                timestamps.append(datetime.fromisoformat(ts))
            except ValueError:
                pass

    if round_secs:
        total_seconds = round(sum(round_secs), 1)
        mean_round_s = round(statistics.mean(round_secs), 1)
        median_round_s = round(statistics.median(round_secs), 1)
        duration_source = "medido (round_seconds)"
    elif len(timestamps) >= 2:
        total_seconds = round((timestamps[-1] - timestamps[0]).total_seconds(), 1)
        deltas = [
            (timestamps[i] - timestamps[i - 1]).total_seconds()
            for i in range(1, len(timestamps))
            if 0 < (timestamps[i] - timestamps[i - 1]).total_seconds() < 3600
        ]
        mean_round_s = round(statistics.mean(deltas), 1) if deltas else None
        median_round_s = round(statistics.median(deltas), 1) if deltas else None
        duration_source = "estimado (delta timestamps)"
    else:
        total_seconds = mean_round_s = median_round_s = None
        duration_source = "indisponível"

    # Latência por papel
    latency_by_role: dict[str, Optional[float]] = {}
    for role in ("proposal", "critique", "revision", "synthesis"):
        lats = [it["latency_s"] for it in all_interactions if it.get("role") == role and it.get("latency_s") is not None]
        latency_by_role[role] = round(statistics.mean(lats), 2) if lats else None

    # Volume textual e tokens
    total_chars = sum(len(it.get("content", "")) for it in all_interactions)
    mean_chars_int = round(total_chars / len(all_interactions), 1) if all_interactions else 0.0
    chars_per_round = [sum(len(it.get("content", "")) for it in r.get("interactions", [])) for r in rounds]

    has_tokens = any(it.get("tokens_in") is not None for it in all_interactions)
    if has_tokens:
        tokens_in = sum(it.get("tokens_in") or 0 for it in all_interactions)
        tokens_out = sum(it.get("tokens_out") or 0 for it in all_interactions)
        tokens_thinking = sum(it.get("tokens_thinking") or 0 for it in all_interactions)
        token_source = "medido (usage_metadata)"
    else:
        # Aproximação padrão (~4 chars/token) para execuções antigas sem usage_metadata
        tokens_in = None
        tokens_out = None
        tokens_thinking = None
        token_source = "estimado (~4 chars/token)"

    # Custo de referência (plano pago API) vs custo real (cota gratuita + local)
    if has_tokens:
        ref_in = tokens_in or 0
        ref_out = (tokens_out or 0) + (tokens_thinking or 0)
    else:
        # Estima saída apenas para provedores Gemini (~4 chars/token) e entrada ~1.2x saída
        gemini_chars = sum(
            len(it.get("content", "")) for it in all_interactions if "gemini" in it.get("model", "").lower()
        )
        ref_out = round(gemini_chars / 4)
        ref_in = round(ref_out * 1.2)
    cost_ref_usd = round((ref_in / 1e6) * PRICE_IN_PER_1M_USD + (ref_out / 1e6) * PRICE_OUT_PER_1M_USD, 4)
    cost_ref_brl = round(cost_ref_usd * BRL_PER_USD, 4)

    # Busca na web e raciocínio (thinking)
    queries_count = sum(len(it.get("search_queries", [])) for it in all_interactions)
    urls = {
        h.get("url")
        for it in all_interactions
        for h in it.get("search_results", [])
        if h.get("url")
    }
    thoughts_all = [
        it for it in all_interactions
        if (it.get("thoughts") or "").strip() or (it.get("tokens_thinking") or 0) > 0
    ]
    pct_thoughts_all = round(100.0 * len(thoughts_all) / len(all_interactions), 1) if all_interactions else 0.0
    thinking_roles = [it for it in all_interactions if it.get("role") in ("critique", "synthesis")]
    thoughts_tr = [
        it for it in thinking_roles
        if (it.get("thoughts") or "").strip() or (it.get("tokens_thinking") or 0) > 0
    ]
    pct_thoughts_thinking_roles = (
        round(100.0 * len(thoughts_tr) / len(thinking_roles), 1) if thinking_roles else 0.0
    )
    summaries_tr = [it for it in thinking_roles if (it.get("thoughts") or "").strip()]
    pct_thought_summaries_tr = (
        round(100.0 * len(summaries_tr) / len(thinking_roles), 1) if thinking_roles else 0.0
    )

    # Notas por rodada
    round_series = []
    crit_c_list, crit_p_list, synth_m_list = [], [], []
    crit_by_letter: dict[str, list[float]] = {k: [] for k in CRITERIA_LABELS}
    for r, chars in zip(rounds, chars_per_round):
        sc = parse_round_scores(r)
        if sc["crit_creativity"] is not None:
            crit_c_list.append(sc["crit_creativity"])
        if sc["crit_plausibility"] is not None:
            crit_p_list.append(sc["crit_plausibility"])
        if sc["synth_mean"] is not None:
            synth_m_list.append(sc["synth_mean"])
        for k, v in sc["synth_criteria"].items():
            if k in crit_by_letter:
                crit_by_letter[k].append(v)

        lats_r = {
            it.get("role"): it.get("latency_s")
            for it in r.get("interactions", [])
            if it.get("latency_s") is not None
        }
        toks_r = {
            "in": sum(it.get("tokens_in") or 0 for it in r.get("interactions", [])),
            "out": sum(it.get("tokens_out") or 0 for it in r.get("interactions", [])),
            "thinking": sum(it.get("tokens_thinking") or 0 for it in r.get("interactions", [])),
        }
        hits_r = sum(len(it.get("search_results", [])) for it in r.get("interactions", []))
        round_series.append({
            "round": r.get("round"),
            "lever": r.get("lever"),
            "chars": chars,
            "round_seconds": r.get("round_seconds"),
            "latencies": lats_r,
            "tokens": toks_r,
            "search_hits": hits_r,
            **sc,
        })

    return {
        "run_id": run_dir.name,
        "regime": regime,
        "mode": mode,
        "variant": variant,
        "rounds": len(rounds),
        "interactions": len(all_interactions),
        "models": models,
        "total_seconds": total_seconds,
        "mean_round_s": mean_round_s,
        "median_round_s": median_round_s,
        "duration_source": duration_source,
        "latency_by_role": latency_by_role,
        "total_chars": total_chars,
        "mean_chars_per_interaction": mean_chars_int,
        "tokens_in": tokens_in,
        "tokens_out": tokens_out,
        "tokens_thinking": tokens_thinking,
        "token_source": token_source,
        "cost_real_usd": 0.0,
        "cost_ref_usd": cost_ref_usd,
        "cost_ref_brl": cost_ref_brl,
        "search_queries_count": queries_count,
        "unique_urls_count": len(urls),
        "pct_thoughts_all": pct_thoughts_all,
        "pct_thoughts_thinking_roles": pct_thoughts_thinking_roles,
        "pct_thought_summaries_tr": pct_thought_summaries_tr,
        "crit_creativity_mean": round(statistics.mean(crit_c_list), 2) if crit_c_list else None,
        "crit_plausibility_mean": round(statistics.mean(crit_p_list), 2) if crit_p_list else None,
        "crit_parsed_rounds": len(crit_p_list),
        "synth_mean": round(statistics.mean(synth_m_list), 2) if synth_m_list else None,
        "synth_parsed_rounds": len(synth_m_list),
        "synth_by_criterion": {
            k: round(statistics.mean(v), 2) if v else None for k, v in crit_by_letter.items()
        },
        "round_series": round_series,
        "raw_rounds_ref": rounds,
    }


def generate_markdown(runs: list[dict[str, Any]]) -> str:
    """Gera tabelas em Markdown com todos os resultados calculados."""
    lines = [
        "# Resumo quantitativo das execuções da arena",
        "",
        f"> Gerado automaticamente por `code/arena/analyze.py` em {datetime.now():%Y-%m-%d %H:%M}.",
        "> Custo real pago = **US\\$ 0,00** (cota gratuita Google AI Studio + Ollama local). "
        f"Custo de referência estimado/medido com tabela Gemini Flash-Lite (US\\$ {PRICE_IN_PER_1M_USD:.2f}/1M entrada, "
        f"US\\$ {PRICE_OUT_PER_1M_USD:.2f}/1M saída+thinking; câmbio R\\$ {BRL_PER_USD:.2f}/USD).",
        "",
        "## 1. Visão geral por execução",
        "",
        "| execução | regime | modo | rodadas | interações | duração total | média/rodada | chars totais | chars/fala | modelos |",
        "|:--|:--|:--|--:|--:|--:|--:|--:|--:|:--|",
    ]
    for r in runs:
        dur = f"{r['total_seconds']:.0f} s ({r['duration_source']})" if r["total_seconds"] is not None else "—"
        med_r = f"{r['mean_round_s']:.1f} s" if r["mean_round_s"] is not None else "—"
        lines.append(
            f"| `{r['run_id']}` | {r['regime']} | {r['mode']} ({r['variant']}) | {r['rounds']} | {r['interactions']} | "
            f"{dur} | {med_r} | {r['total_chars']} | {r['mean_chars_per_interaction']:.0f} | {', '.join(r['models'])} |"
        )

    lines += [
        "",
        "## 2. Qualidade (notas do Crítico e do Sintetizador)",
        "",
        "| execução | regime | criat. crítico | plaus. crítico | n crítico | média veredito (a–f) | n sint. | (a) lóg. | (b) dad. | (c) esp. | (d) fon. | (e) rob. | (f) cria. |",
        "|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|",
    ]
    for r in runs:
        fmt = lambda v: f"{v:.2f}" if v is not None else "—"  # noqa: E731
        sc = r["synth_by_criterion"]
        lines.append(
            f"| `{r['run_id']}` | {r['regime']} | {fmt(r['crit_creativity_mean'])} | {fmt(r['crit_plausibility_mean'])} | "
            f"{r['crit_parsed_rounds']} | {fmt(r['synth_mean'])} | {r['synth_parsed_rounds']} | "
            f"{fmt(sc['a'])} | {fmt(sc['b'])} | {fmt(sc['c'])} | {fmt(sc['d'])} | {fmt(sc['e'])} | {fmt(sc['f'])} |"
        )

    lines += [
        "",
        "## 3. Métricas operacionais (tokens, busca, raciocínio e custo de referência)",
        "",
        "| execução | tokens entrada | tokens saída | tokens thinking | origem tokens | consultas web | URLs únicas | % falas c/ thinking (papéis c/ thinking) | custo ref. (USD / BRL) |",
        "|:--|--:|--:|--:|:--|--:|--:|--:|--:|",
    ]
    for r in runs:
        ti = str(r["tokens_in"]) if r["tokens_in"] is not None else "—"
        to = str(r["tokens_out"]) if r["tokens_out"] is not None else "—"
        tt = str(r["tokens_thinking"]) if r["tokens_thinking"] is not None else "—"
        lines.append(
            f"| `{r['run_id']}` | {ti} | {to} | {tt} | {r['token_source']} | {r['search_queries_count']} | "
            f"{r['unique_urls_count']} | {r['pct_thoughts_all']}% ({r['pct_thoughts_thinking_roles']}% tok / {r['pct_thought_summaries_tr']}% texto) | "
            f"US\\$ {r['cost_ref_usd']:.4f} / R\\$ {r['cost_ref_brl']:.4f} |"
        )

    v3_runs = [r for r in runs if r["regime"] == "v3-instrumentado"]
    if v3_runs:
        lines += ["", "## 4. Latência média por papel e detalhe das rodadas v3", ""]
        for r in v3_runs:
            lat = r["latency_by_role"]
            lines.append(
                f"- **`{r['run_id']}`** — latência média (s): proposta={lat.get('proposal')}, "
                f"crítica={lat.get('critique')}, revisão={lat.get('revision')}, síntese={lat.get('synthesis')}"
            )
        lines += [
            "",
            "| execução | rodada | alavanca | duração (s) | chars | hits busca | tokens in/out/think | média (a–f) | criat./plaus. crítico |",
            "|:--|--:|:--|--:|--:|--:|:--|--:|--:|",
        ]
        for r in v3_runs:
            for rs in r["round_series"]:
                tk = rs["tokens"]
                sm = f"{rs['synth_mean']:.2f}" if rs["synth_mean"] is not None else "—"
                cc = f"{rs['crit_creativity']:.1f}" if rs["crit_creativity"] is not None else "—"
                cp = f"{rs['crit_plausibility']:.1f}" if rs["crit_plausibility"] is not None else "—"
                dur = f"{rs['round_seconds']:.1f}" if rs["round_seconds"] is not None else "—"
                lines.append(
                    f"| `{r['run_id']}` | {rs['round']} | {rs['lever'] or '—'} | {dur} | {rs['chars']} | "
                    f"{rs['search_hits']} | {tk['in']}/{tk['out']}/{tk['thinking']} | {sm} | {cc}/{cp} |"
                )

    return "\n".join(lines) + "\n"


def plot_evolucao(runs: list[dict[str, Any]], out_path: Path) -> None:
    """Figura 1: evolução do volume textual e das notas entre regimes v1, v2 e v3."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=300)

    palette = {
        "v1-remoto": ("#2563eb", "-"),
        "v2-hibrido-local": ("#dc2626", "--"),
        "v3-instrumentado": ("#059669", "-"),
    }
    short_mode = {"dystopia": "Distopia", "utopia": "Utopia"}
    markers = {"dystopia": "o", "utopia": "s"}

    for r in runs:
        color, ls = palette.get(r["regime"], ("#4b5563", "-"))
        marker = markers.get(r["mode"], "^")
        label = f"{r['regime']} · {short_mode.get(r['mode'], r['mode'])}"
        xs = [rs["round"] for rs in r["round_series"]]
        ys_chars = [rs["chars"] / 1000.0 for rs in r["round_series"]]
        ax1.plot(xs, ys_chars, linestyle=ls, marker=marker, markersize=3.5, color=color, alpha=0.85, label=label)

        pts = [(rs["round"], rs["synth_mean"]) for rs in r["round_series"] if rs["synth_mean"] is not None]
        if pts:
            ax2.plot(
                [p[0] for p in pts],
                [p[1] for p in pts],
                linestyle=ls,
                marker=marker,
                markersize=4.0,
                color=color,
                alpha=0.9,
                label=label,
            )

    ax1.set_title("A. Volume textual por rodada (k caracteres)")
    ax1.set_xlabel("Rodada")
    ax1.set_ylabel("Milhares de caracteres / rodada")
    ax1.set_xticks([1, 5, 10, 15, 20])
    ax1.grid(True, alpha=0.25)
    ax1.legend(fontsize=7.5, loc="upper right")

    ax2.set_title("B. Nota média do Sintetizador — critérios (a)–(f)")
    ax2.set_xlabel("Rodada")
    ax2.set_ylabel("Nota média (0 a 10)")
    ax2.set_xticks([1, 5, 10, 15, 20])
    ax2.set_ylim(0, 10.2)
    ax2.grid(True, alpha=0.25)
    ax2.legend(fontsize=7.5, loc="center right")

    fig.tight_layout()
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


def plot_metricas_v3(runs: list[dict[str, Any]], out_path: Path) -> None:
    """Figura 2: latência e consumo de tokens por papel nas execuções v3 instrumentadas."""
    v3_runs = [r for r in runs if r["regime"] == "v3-instrumentado"]
    if not v3_runs:
        return

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=300)
    roles = ["proposal", "critique", "revision", "synthesis"]
    role_pt = {"proposal": "Proposta", "critique": "Crítica", "revision": "Revisão", "synthesis": "Síntese"}
    colors = {"proposal": "#3b82f6", "critique": "#ef4444", "revision": "#f59e0b", "synthesis": "#10b981"}

    # Painel A: latência por rodada (primeiro run v3 ou média se houver dois)
    ref_run = v3_runs[0]
    xs = [rs["round"] for rs in ref_run["round_series"]]
    for role in roles:
        ys = [rs["latencies"].get(role) or 0.0 for rs in ref_run["round_series"]]
        ax1.plot(xs, ys, marker="o", markersize=4, color=colors[role], label=role_pt[role])
    ax1.set_title(f"A. Latência por papel ({ref_run['mode']}, v3)")
    ax1.set_xlabel("Rodada")
    ax1.set_ylabel("Latência (s)")
    ax1.grid(True, alpha=0.25)
    ax1.legend(fontsize=8)

    # Painel B: tokens médios por papel (entrada, saída, thinking) agregando todas as falas v3
    in_means, out_means, th_means = [], [], []
    for role in roles:
        its = [
            it
            for r in v3_runs
            for rd in r["raw_rounds_ref"]
            for it in rd.get("interactions", [])
            if it.get("role") == role
        ]
        in_means.append(statistics.mean([it.get("tokens_in") or 0 for it in its]) if its else 0)
        out_means.append(statistics.mean([it.get("tokens_out") or 0 for it in its]) if its else 0)
        th_means.append(statistics.mean([it.get("tokens_thinking") or 0 for it in its]) if its else 0)

    x_pos = list(range(len(roles)))
    width = 0.25
    ax2.bar([x - width for x in x_pos], in_means, width, label="Entrada", color="#64748b")
    ax2.bar(x_pos, out_means, width, label="Saída", color="#2563eb")
    ax2.bar([x + width for x in x_pos], th_means, width, label="Thinking", color="#8b5cf6")
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels([role_pt[r] for r in roles])
    ax2.set_title("B. Tokens médios por fala em v3")
    ax2.set_ylabel("Tokens médios")
    ax2.grid(True, axis="y", alpha=0.25)
    ax2.legend(fontsize=8)

    fig.tight_layout()
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ARTICLE_DIR.mkdir(parents=True, exist_ok=True)

    runs = []
    for d in sorted(EXP_DIR.glob("*")):
        if not d.is_dir() or d.name.startswith("_"):
            continue
        res = analyze_run(d)
        if res is not None:
            runs.append(res)

    if not runs:
        raise RuntimeError(f"Nenhuma execução encontrada em {EXP_DIR}")

    md = generate_markdown(runs)
    (OUT_DIR / "resumo_execucoes.md").write_text(md, encoding="utf-8")

    plot_evolucao(runs, ARTICLE_DIR / "fig_arena_evolucao.png")
    plot_metricas_v3(runs, ARTICLE_DIR / "fig_arena_metricas.png")

    # Remove raw_rounds_ref antes de serializar JSON
    json_runs = [{k: v for k, v in r.items() if k != "raw_rounds_ref"} for r in runs]
    (OUT_DIR / "resumo_execucoes.json").write_text(
        json.dumps(json_runs, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Analisadas {len(runs)} execuções. Saídas em {OUT_DIR} e {ARTICLE_DIR}.")


if __name__ == "__main__":
    main()
