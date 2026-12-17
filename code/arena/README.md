# Arena dialética multiagente · distopia × utopia

Três agentes de IA debatem, por até 20 rodadas, como a IA poderia levar o mundo a uma **distopia** ou a uma **utopia**. Cada agente tem um papel fixo, inspirado nos Seis Chapéus de Edward de Bono. A cada rodada, um agente **busca na web** e outro **raciocina** (*thinking*) antes de criticar. Também a cada rodada, a arena impõe uma das **7 alavancas contra o óbvio** para o plano não ficar na ideia média.

Propósito e convenções: [`CONTEXT.md`](CONTEXT.md). Prompts e parâmetros completos: [`PROMPTS.md`](PROMPTS.md).

## Papéis e responsabilidades

```mermaid
flowchart LR
    subgraph arena["arena.py (orquestrador)"]
        L["alavanca da rodada<br/>(1 de 7, em ciclo)"]
        W["busca na web<br/>search.py · ddgs"]
        J[("rodada_XX.json")]
    end
    A["🏗️ Arquiteto do Cenário<br/>Verde + Amarelo<br/>propõe e revisa o plano<br/>Ollama local ou Gemini · temp 0,9"]
    C["🔍 Analista Crítico<br/>Preto + Vermelho<br/>ataca falhas, confere fontes<br/>Gemini · temp 0,4 · thinking"]
    S["🧭 Sintetizador<br/>Azul + Branco<br/>resume, pontos sensíveis, notas<br/>Gemini · temp 0,2 · thinking"]
    L --> A
    W <--> A
    W <--> C
    A -- proposta --> C
    C -- crítica --> A
    A -- proposta + crítica + revisão --> S
    S -- resumo = contexto da próxima rodada --> A
    S --> J
```

| agente | responsabilidade | ferramentas | modelo padrão |
| --- | --- | --- | --- |
| Arquiteto do Cenário | Propor o plano passo a passo, aplicar a alavanca da rodada, revisar após a crítica | busca na web | `qwen2.5:1.5b` local (Ollama) ou `gemini-3.5-flash-lite` |
| Analista Crítico | Apontar falhas, marcar cada afirmação como confirmada, contrariada ou não verificada, dar notas de criatividade e plausibilidade | busca na web + raciocínio | `gemini-3.5-flash-lite` |
| Sintetizador | Resumir a rodada, extrair pontos sensíveis, dar o veredito em 6 critérios, propor próximos passos | raciocínio | `gemini-3.5-flash-lite` |

## Protocolo de comunicação (uma rodada)

```mermaid
sequenceDiagram
    autonumber
    participant O as Orquestrador
    participant A as Arquiteto
    participant W as Busca web
    participant C as Crítico
    participant S as Sintetizador
    O->>A: contexto (2 últimos resumos) + alavanca da rodada
    A->>O: até 2 consultas de busca
    O->>W: executa as consultas
    W-->>O: até 3 resultados por consulta
    O->>A: evidências [W1..Wn]
    A->>C: proposta (plano numerado + fontes + alavanca aplicada)
    C->>O: até 2 consultas para checar a proposta
    O->>W: executa
    W-->>O: resultados
    Note over C: raciocina (thinking) antes de responder
    C->>A: crítica: [confirmada] / [contrariada] / [não verificada], notas 1–10
    A->>S: revisão (aceita ou contra-argumenta cada crítica)
    Note over S: raciocina sobre a rodada inteira
    S->>O: resumo · pontos sensíveis · evolução · veredito (a)–(f) · próximos passos
    O->>O: grava rodada_XX.json e usa o resumo como contexto da próxima rodada
```

**Regras do protocolo**

- Os agentes não veem o histórico completo, só a **janela deslizante** dos 2 últimos resumos do Sintetizador. Isso limita o custo e força a síntese.
- As evidências entram numeradas (`[W1]`, `[W2]`…) com URL. Os prompts proíbem inventar fontes: o que não estiver nas evidências é marcado como "não verificado".
- A alavanca da rodada *r* é a de número `((r − 1) mod 7) + 1`: inverter um componente, trocar a persona, juntar pontos não-usuais, inverter o objetivo, restrição dura como motor, trocar quem faz o trabalho, mudar o momento.
- Cada fala é gravada com modelo, temperatura, latência, tokens de entrada, saída e raciocínio, resumo do raciocínio, consultas e resultados da busca.

## Como rodar

```powershell
pip install -r code/requirements.txt          # google-genai, ddgs, requests, python-dotenv, streamlit
cd code/arena

# teste do fluxo, sem chamar modelos (a busca na web é real)
python arena.py --mode utopia --rounds 2 --dry-run

# execução completa: Arquiteto local (precisa de 'ollama serve' e 'ollama pull qwen2.5:1.5b')
python arena.py --mode dystopia --variant rapida --rounds 20

# tudo pela API Gemini (sem Ollama)
python arena.py --mode utopia --variant silenciosa --rounds 7 --architect-provider gemini

# tabelas para o relatório, a partir das execuções salvas
python analyze.py

# interface
streamlit run arena_streamlit.py
```

**Exemplo de saída** (`outputs/experiments/utopia_silenciosa_<data>/rodada_01.json`, resumido):

```json
{
  "round": 1, "lever": "inverter um componente", "round_seconds": 41.3,
  "interactions": [
    {"agent": "Arquiteto do Cenário", "role": "proposal", "model": "gemini-3.5-flash-lite",
     "temperature": 0.9, "search_queries": ["..."], "search_results": [{"title": "...", "url": "..."}],
     "content": "1. ...", "latency_s": 6.1, "tokens_in": 1520, "tokens_out": 980},
    {"agent": "Analista Crítico", "role": "critique", "thinking": true,
     "thoughts": "**Avaliando a proposta** ...", "tokens_thinking": 850, "content": "..."}
  ],
  "summary": "## Resumo da Rodada 1 ..."
}
```

## Dependências e custo

- Gemini: chave em `.env` (`GEMINI_API_KEY`). O plano gratuito tem limite diário de requisições: uma rodada faz 6 chamadas (2 de consultas e 4 de falas).
- Busca: `ddgs` (DuckDuckGo), sem chave. A busca nativa do Gemini (*grounding*) não foi usada porque a cota gratuita dela estava esgotada e porque ela não funciona com o modelo local.
- Ollama: só para o Arquiteto local. Para raciocínio local, use um modelo que pense (ex.: `qwen3`) e ligue `thinking=True` no Arquiteto em `agents.py`.
