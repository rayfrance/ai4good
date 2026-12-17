"""
Aplicação de demonstração do sistema multiagente Distopia/Utopia.

Mostra os papéis de cada agente, onde cada modelo roda (LOCAL via Ollama ou
REMOTO via Gemini), a interação ao vivo rodada a rodada, os pontos sensíveis
resumidos periodicamente e os arquivos salvos a cada rodada.

Uso:
    streamlit run code/arena/arena_streamlit.py
"""

import argparse
import json
import re
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))

from agents import get_agents, get_system_prompt  # noqa: E402
from arena import run  # noqa: E402

OUTPUT_DIR = Path(__file__).resolve().parents[2] / "outputs" / "experiments"
VARIANTS = ["rapida", "lenta", "silenciosa", "estrondosa", "dolorosa", "indolor", "benefica", "maldosa"]
AVATARS = {"Arquiteto do Cenário": "🏗️", "Analista Crítico": "🔍", "Sintetizador": "🧭"}
ROLE_LABEL = {
    "proposal": "Proposta",
    "critique": "Crítica",
    "revision": "Revisão",
    "synthesis": "Síntese / Pontos sensíveis",
}

st.set_page_config(page_title="AI4Good · Multiagente", page_icon="🤖", layout="wide")


# ---------------------------------------------------------------------------
# Componentes visuais
# ---------------------------------------------------------------------------

def badge(provider: str) -> str:
    """Selo indicando onde o modelo roda."""
    return "🖥️ **LOCAL** (Ollama)" if provider == "ollama" else "☁️ **REMOTO** (API Gemini)"


def render_agent_cards() -> None:
    """Exibe um card por agente com papel, chapéus e modelo."""
    cols = st.columns(3)
    for col, ag in zip(cols, get_agents()):
        with col.container(border=True):
            st.markdown(f"### {AVATARS.get(ag.name, '🤖')} {ag.name}")
            st.caption(ag.hat_colors)
            st.write(ag.role)
            st.markdown(f"{badge(ag.provider)}  \n`{ag.model_name}`")


def render_flow() -> None:
    """Diagrama da mecânica de comunicação de cada rodada."""
    st.graphviz_chart(
        """
        digraph {
          rankdir=LR; node [shape=box, style="rounded,filled", fillcolor="#eef2ff"];
          C [label="Contexto\\n(resumos anteriores)"]; L [label="Alavanca\\nda rodada"];
          W [label="🌐 busca na web\\n(ddgs)", fillcolor="#dcfce7"];
          A1 [label="🏗️ Arquiteto\\npropõe"]; K [label="🔍 Crítico\\nanalisa (thinking)"];
          A2 [label="🏗️ Arquiteto\\nrevisa"]; S [label="🧭 Sintetizador\\nresume + notas (thinking)"];
          F [label="💾 rodada_XX.json", shape=note, fillcolor="#fef3c7"];
          C -> A1; L -> A1; W -> A1; W -> K; A1 -> K -> A2 -> S -> F; S -> C [style=dashed, label="próxima rodada"];
        }
        """
    )


def extrair_pontos_sensiveis(resumo: str) -> str:
    """Extrai a seção '## Pontos Sensíveis' do resumo do Sintetizador."""
    m = re.search(r"#+\s*Pontos Sens[ií]veis(.*?)(?=\n#+\s|\Z)", resumo, re.S | re.I)
    return m.group(1).strip() if m else resumo[:800]


def render_interacao(it: dict, provider_por_agente: dict) -> None:
    """Exibe uma mensagem do diálogo entre agentes."""
    with st.chat_message(it["agent"], avatar=AVATARS.get(it["agent"], "🤖")):
        loc = "🖥️ local" if provider_por_agente.get(it["agent"]) == "ollama" else "☁️ remoto"
        lat = f" · {it['latency_s']} s" if it.get("latency_s") else ""
        st.markdown(f"**{it['agent']}** · {ROLE_LABEL.get(it['role'], it['role'])} · `{it['model']}` · {loc}{lat}")
        if it.get("search_queries"):
            with st.expander(f"🌐 busca na web: {len(it.get('search_results', []))} resultados"):
                st.markdown("**consultas:** " + " · ".join(f"`{q}`" for q in it["search_queries"]))
                for h in it.get("search_results", []):
                    st.markdown(f"- [{h['title']}]({h['url']})")
        if it.get("thoughts"):
            with st.expander(f"🧠 raciocínio ({it.get('tokens_thinking') or '?'} tokens)"):
                st.markdown(it["thoughts"])
        st.markdown(it["content"])


def render_rodada(dados: dict, provider_por_agente: dict, expandida: bool = False) -> None:
    """Exibe uma rodada completa (diálogo + pontos sensíveis)."""
    with st.expander(f"Rodada {dados['round']}", expanded=expandida):
        for it in dados["interactions"]:
            render_interacao(it, provider_por_agente)
        st.warning("**⚠️ Pontos sensíveis**\n\n" + extrair_pontos_sensiveis(dados["summary"]))


# ---------------------------------------------------------------------------
# Execução ao vivo
# ---------------------------------------------------------------------------

def executar_ao_vivo(mode: str, variant: str, num_rounds: int, dry_run: bool, architect_provider: str) -> None:
    """Roda a arena (mesmo código da linha de comando) e mostra cada fala ao chegar."""
    providers = {a.name: a.provider for a in get_agents(architect_provider)}
    progresso = st.progress(0.0, text="Iniciando...")
    estado = {"rodada": 0, "falas": 0}

    def ao_falar(rodada: int, it: dict) -> None:
        if rodada != estado["rodada"]:
            estado["rodada"] = rodada
            st.subheader(f"🔁 Rodada {rodada}/{num_rounds} · alavanca: {it.get('lever', '')}")
        estado["falas"] += 1
        render_interacao(it, providers)
        if it["role"] == "synthesis":
            st.warning("**⚠️ Pontos sensíveis**\n\n" + extrair_pontos_sensiveis(it["content"]))
            st.divider()
        progresso.progress(min(estado["falas"] / (4 * num_rounds), 1.0),
                           text=f"Rodada {rodada}/{num_rounds}: {it['agent']} terminou")

    args = argparse.Namespace(
        mode=mode, variant=variant, rounds=num_rounds, architect_provider=architect_provider,
        architect_model=None, model=None, output_dir=str(OUTPUT_DIR), resume_dir=None,
        pause=1.0, dry_run=dry_run,
    )
    with st.spinner("Agentes buscando, pensando e debatendo..."):
        saida = run(args, on_interaction=ao_falar)
    progresso.progress(1.0, text="Concluído!")
    st.success(f"✅ Arquivos em `{saida}`")


# ---------------------------------------------------------------------------
# Visualização de execuções salvas
# ---------------------------------------------------------------------------

def visualizar_salvas() -> None:
    """Permite navegar por execuções já gravadas em disco."""
    runs = sorted([d for d in OUTPUT_DIR.glob("*") if d.is_dir()], reverse=True) if OUTPUT_DIR.exists() else []
    if not runs:
        st.info("Nenhuma execução salva ainda.")
        return
    escolha = st.selectbox("Execução", runs, format_func=lambda p: p.name)
    rodadas = []
    for arq in sorted(escolha.glob("rodada_*.json")):
        with open(arq, encoding="utf-8") as f:
            rodadas.append(json.load(f))
    if not rodadas:
        st.info("Execução sem rodadas salvas.")
        return

    providers = {it["agent"]: it.get("provider", "ollama" if "qwen" in it["model"] or "llama" in it["model"] else "gemini")
                 for r in rodadas for it in r["interactions"]}
    c1, c2, c3 = st.columns(3)
    c1.metric("Rodadas", len(rodadas))
    c2.metric("Mensagens", sum(len(r["interactions"]) for r in rodadas))
    c3.metric("Modelos", ", ".join(sorted({it["model"] for r in rodadas for it in r["interactions"]})))
    for i, r in enumerate(rodadas):
        render_rodada(r, providers, expandida=(i == len(rodadas) - 1))


# ---------------------------------------------------------------------------
# Apresentação (o que o professor pede para mostrar)
# ---------------------------------------------------------------------------

def render_apresentacao(mode: str) -> None:
    """Diagrama, agentes/modelos/prompts e resumos das rodadas 1, 5 e 20."""
    st.subheader("1. Diagrama do loop")
    render_flow()

    st.subheader("2. Agentes, modelos e prompts (perfis)")
    for ag in get_agents():
        with st.expander(f"{AVATARS.get(ag.name, '🤖')} {ag.name} — `{ag.model_name}` ({badge(ag.provider)})"):
            st.caption(ag.hat_colors)
            st.code(get_system_prompt(ag, mode), language=None, wrap_lines=True)

    st.subheader("3. Resumos das rodadas 1, 5 e 20")
    runs = [d for d in OUTPUT_DIR.glob(f"{mode}_*") if d.is_dir() and (d / "rodada_20.json").exists()] \
        if OUTPUT_DIR.exists() else []
    if not runs:
        st.info("Ainda não há execução completa (20 rodadas) para este modo.")
        return
    escolha = st.selectbox("Execução completa", sorted(runs, reverse=True), format_func=lambda p: p.name,
                           key=f"apres_{mode}")
    for n in (1, 5, 20):
        with open(escolha / f"rodada_{n:02d}.json", encoding="utf-8") as f:
            dados = json.load(f)
        with st.container(border=True):
            st.markdown(f"#### Rodada {n}")
            st.markdown(dados["summary"])


# ---------------------------------------------------------------------------
# Página
# ---------------------------------------------------------------------------

st.title("🤖 AI4Good — Sistema Multiagente Distopia / Utopia")
st.caption("3 agentes com papéis distintos (Seis Chapéus do Pensamento) · LLM remota + SLM local · loop automatizado")

render_agent_cards()

with st.sidebar:
    st.header("⚙️ Configuração")
    mode = st.radio("Modo", ["dystopia", "utopia"], format_func=lambda m: "Distopia" if m == "dystopia" else "Utopia")
    variant = st.selectbox("Variante", VARIANTS)
    num_rounds = st.slider("Rodadas", 1, 30, 20)
    architect_provider = st.radio("Arquiteto roda em", ["ollama", "gemini"],
                                  format_func=lambda p: "local (Ollama)" if p == "ollama" else "remoto (Gemini)")
    dry_run = st.checkbox("Dry-run (sem chamar modelos)", value=False)
    iniciar = st.button("▶️ Iniciar experimento", type="primary", use_container_width=True)
    st.divider()
    st.markdown("**Requisitos atendidos**\n\n"
                "1. Remoto (Gemini) + local (Qwen2.5 1.5B)\n2. 3 agentes\n3. Papéis + comunicação\n"
                "4. Resumo de pontos sensíveis\n5. Resultados em arquivo\n6. Loop ≥ 20 rodadas\n"
                "7. Busca na web em tempo de execução\n8. Raciocínio (thinking) no Crítico e no Sintetizador")

aba_live, aba_apres, aba_hist, aba_fluxo = st.tabs(
    ["🔴 Execução ao vivo", "🎤 Apresentação (R1/R5/R20)", "📂 Execuções salvas", "🔀 Mecânica"]
)
with aba_fluxo:
    render_flow()
with aba_apres:
    render_apresentacao(mode)
with aba_hist:
    visualizar_salvas()
with aba_live:
    if iniciar:
        executar_ao_vivo(mode, variant, num_rounds, dry_run, architect_provider)
    else:
        st.info("Configure na barra lateral e clique em **Iniciar experimento**.")
