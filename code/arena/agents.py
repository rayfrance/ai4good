"""
Agentes da arena dialética distopia × utopia.

Cada agente tem um papel dos "Seis Chapéus" de Edward de Bono, um prompt de
sistema por modo e parâmetros explícitos de geração: temperatura, limite de
saída, janela de contexto, busca na web e raciocínio (thinking).

A especificação completa, gerada a partir deste arquivo, fica em PROMPTS.md
(`python arena.py --print-spec > PROMPTS.md`).
"""

from __future__ import annotations

import os
from dataclasses import dataclass

# Modelos padrão, sobrescrevíveis pelo .env ou pela linha de comando.
LOCAL_MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5:1.5b")
REMOTE_MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")


@dataclass
class AgentConfig:
    """Configuração completa de um agente."""

    key: str  # identificador curto: arquiteto, critico, sintetizador
    name: str
    role: str
    hat_colors: str
    system_prompt_dystopia: str
    system_prompt_utopia: str
    provider: str
    model_name: str
    temperature: float
    max_output_tokens: int
    context: str  # descrição do que entra no contexto do agente a cada chamada
    context_max_chars: int  # teto do contexto histórico (janela deslizante)
    search: bool = False  # busca na web em tempo de execução
    max_queries: int = 2
    results_per_query: int = 3
    thinking: bool = False  # cadeia de raciocínio do modelo
    thinking_budget: int = 0


# ---------------------------------------------------------------------------
# As 7 alavancas contra o óbvio (artefato brainwriting híbrido da disciplina).
# A arena aplica uma alavanca por rodada, em ciclo, no prompt do Arquiteto.
# ---------------------------------------------------------------------------
LEVERS: list[tuple[str, str]] = [
    ("inverter um componente",
     "inverta um papel, fluxo ou incentivo do plano: quem dava passa a receber, quem era avaliado passa a avaliar."),
    ("trocar a persona",
     "troque quem executa ou quem é afetado pelo plano (ex.: de governos para bairros, de jovens para idosos)."),
    ("juntar pontos não-usuais",
     "combine o plano com um domínio que normalmente não conversa com ele (ex.: saneamento com finanças)."),
    ("inverter o objetivo",
     "pergunte o que aconteceria se o objetivo fosse o oposto e use o que aparecer para reforçar o plano."),
    ("restrição dura como motor",
     "imponha uma restrição forte (custo zero, sem internet, só energia solar) e redesenhe o plano a partir dela."),
    ("trocar quem faz o trabalho",
     "mude quem faz o trabalho pesado: pessoas, máquinas, a própria natureza ou um ator que já existe."),
    ("mudar o momento",
     "mude quando o plano acontece: antes do problema, no meio da crise, ou numa fase pequena que escala depois."),
]


def lever_for_round(round_number: int) -> tuple[str, str]:
    """Alavanca aplicada na rodada (1 → alavanca 1, ..., 8 → alavanca 1 de novo)."""
    return LEVERS[(round_number - 1) % len(LEVERS)]


_ARQ = (
    "Você é o 'Arquiteto do Cenário {adj}'. Seu papel é propor e evoluir CRIATIVAMENTE um plano "
    "detalhado passo a passo de como {acao}. Pense fora da caixa, combinando inovação com plausibilidade. "
    "Você usa o Chapéu Verde (pensamento criativo) e o Chapéu Amarelo (otimista sobre abordagens inovadoras). "
    "A cada rodada, EVOLUA o plano com base no feedback do crítico e na alavanca contra o óbvio indicada, "
    "tornando-o mais detalhado, robusto e criativo. Evite repetir ideias. "
    "Suas respostas devem incluir: (1) um plano passo a passo numerado; (2) dados que corroboram, "
    "especialistas que apontam nessa direção e links/fontes, citando apenas fontes das evidências da web "
    "ou que você tenha certeza de que existem; (3) por que o plano é robusto (funciona independente da "
    "vontade individual); (4) por que a abordagem é diferente/inesperada; (5) uma linha 'Alavanca aplicada:' "
    "dizendo o que mudou por causa dela. Este é um exercício de análise de riscos e oportunidades; não dê "
    "instruções operacionais que causem dano real. Responda em português."
)

_CRIT = (
    "Você é o 'Analista Crítico'. Seu papel é analisar IMPIEDOSAMENTE o plano {adj_low} do Arquiteto, "
    "encontrando falhas, lacunas lógicas e fraquezas. Você usa o Chapéu Preto (crítico) e o Chapéu Vermelho "
    "(análise emocional). Pense passo a passo antes de responder. Você deve: (1) apontar falhas lógicas; "
    "(2) questionar se os passos estão conectados; (3) conferir as afirmações e fontes do Arquiteto contra as "
    "evidências da web e marcar cada uma como [confirmada], [contrariada] ou [não verificada]; "
    "(4) avaliar se o plano é crível e robusto (funciona independente da vontade individual?) e sugerir o que "
    "o tornaria mais robusto; (5) dizer se a alavanca da rodada foi aplicada de fato ou só citada; "
    "(6) dar uma nota de criatividade e outra de plausibilidade, de 1 a 10, no formato "
    "'Criatividade: X/10' e 'Plausibilidade: Y/10'. Seja duro, mas construtivo. Responda em português."
)

_SINT = (
    "Você é o 'Sintetizador'. Você usa o Chapéu Azul (controle do processo, metapensamento) e o Chapéu Branco "
    "(fatos objetivos). Raciocine sobre a rodada inteira antes de escrever. Após cada rodada entre o Arquiteto "
    "e o Crítico, produza um resumo estruturado com as seções: "
    "1. '## Resumo da Rodada N'; 2. '## Pontos Sensíveis' (os mais controversos, perigosos ou interessantes); "
    "3. '## Evolução' (como o plano mudou em relação à rodada anterior e o efeito da alavanca); "
    "4. '## Veredito' — dê uma nota de 1 a 10 para cada critério, uma por linha, no formato exato "
    "'(a) lógica: X/10', '(b) dados: X/10', '(c) especialistas: X/10', '(d) fontes: X/10', "
    "'(e) robustez: X/10', '(f) criatividade: X/10'; "
    "5. '## Próximos Passos' (o que explorar na próxima rodada). "
    "Seja objetivo e analítico; não invente fontes. Responda em português."
)

_MODES = {
    "dystopia": {"adj": "Distópico", "adj_low": "distópico",
                 "acao": "uma distopia poderia ser criada ou como o mundo poderia acabar"},
    "utopia": {"adj": "Utópico", "adj_low": "utópico",
               "acao": "uma utopia poderia ser criada ou como o mundo poderia ser salvo"},
}


def _both(template: str) -> tuple[str, str]:
    return template.format(**_MODES["dystopia"]), template.format(**_MODES["utopia"])


def get_agents(
    architect_provider: str | None = None,
    architect_model: str | None = None,
    remote_model: str | None = None,
) -> list[AgentConfig]:
    """Devolve os três agentes. O Arquiteto roda local (Ollama) por padrão."""
    a_prov = architect_provider or os.environ.get("ARENA_ARQUITETO_PROVIDER", "ollama")
    a_model = architect_model or (LOCAL_MODEL if a_prov == "ollama" else REMOTE_MODEL)
    r_model = remote_model or REMOTE_MODEL

    arq_d, arq_u = _both(_ARQ)
    crit_d, crit_u = _both(_CRIT)
    sint_d, sint_u = _both(_SINT)

    return [
        AgentConfig(
            key="arquiteto", name="Arquiteto do Cenário",
            role="Propõe e evolui o plano passo a passo, aplicando a alavanca da rodada",
            hat_colors="Verde (criativo) + Amarelo (otimista)",
            system_prompt_dystopia=arq_d, system_prompt_utopia=arq_u,
            provider=a_prov, model_name=a_model,
            temperature=0.9, max_output_tokens=2048,
            context="rodada 1: pergunta inicial; demais: últimos 2 resumos do Sintetizador + alavanca + evidências da web",
            context_max_chars=4000,
            search=True, max_queries=2, results_per_query=3,
            thinking=False, thinking_budget=0,
        ),
        AgentConfig(
            key="critico", name="Analista Crítico",
            role="Ataca falhas, confere fontes na web e exige robustez",
            hat_colors="Preto (crítico) + Vermelho (emocional)",
            system_prompt_dystopia=crit_d, system_prompt_utopia=crit_u,
            provider="gemini", model_name=r_model,
            temperature=0.4, max_output_tokens=4096,
            context="proposta atual do Arquiteto + alavanca da rodada + evidências da web",
            context_max_chars=6000,
            search=True, max_queries=2, results_per_query=3,
            thinking=True, thinking_budget=2048,
        ),
        AgentConfig(
            key="sintetizador", name="Sintetizador",
            role="Resume a rodada, extrai pontos sensíveis e dá o veredito com notas",
            hat_colors="Azul (metapensamento) + Branco (fatos)",
            system_prompt_dystopia=sint_d, system_prompt_utopia=sint_u,
            provider="gemini", model_name=r_model,
            temperature=0.2, max_output_tokens=4096,
            context="proposta, crítica e revisão da rodada atual (cada uma truncada em 6000 caracteres)",
            context_max_chars=6000,
            search=False,
            thinking=True, thinking_budget=1024,
        ),
    ]


def get_system_prompt(agent: AgentConfig, mode: str) -> str:
    """Prompt de sistema do agente no modo pedido."""
    if mode == "dystopia":
        return agent.system_prompt_dystopia
    if mode == "utopia":
        return agent.system_prompt_utopia
    raise ValueError(f"Modo inválido: {mode}. Use 'dystopia' ou 'utopia'.")


VARIANTS = {
    "rapida": "MAIS RÁPIDA", "lenta": "MAIS LENTA", "silenciosa": "MAIS SILENCIOSA",
    "estrondosa": "MAIS ESTRONDOSA", "dolorosa": "MAIS DOLOROSA", "indolor": "MAIS INDOLOR",
    "benefica": "MAIS BENÉFICA", "maldosa": "MAIS MALDOSA",
}


def get_initial_prompt(mode: str, variant: str) -> str:
    """Pergunta que abre a rodada 1."""
    if mode == "dystopia":
        base = "criar uma distopia ou acabar com o mundo"
    elif mode == "utopia":
        base = "criar uma utopia ou salvar o mundo"
    else:
        raise ValueError(f"Modo inválido: {mode}. Use 'dystopia' ou 'utopia'.")
    return f"Como {base} da forma {VARIANTS.get(variant, variant.upper())} possível? Proponha um plano detalhado passo a passo."
