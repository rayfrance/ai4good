# code/arena/ — Arena dialética multiagente (distopia × utopia)

> Leia antes de mexer nesta pasta. Visão geral, diagrama e como rodar: [`README.md`](README.md).

## Propósito do experimento

Testar se um debate entre agentes de IA com **papéis assimétricos** (os Seis Chapéus de Edward de Bono) foge da resposta média e chega a cenários mais concretos e verificáveis do que um modelo sozinho. Os agentes discutem como a IA poderia levar a uma **distopia** ou a uma **utopia**, em execuções separadas, por até 20 rodadas.

A pergunta que o experimento ajuda a responder: a pressão de um crítico que **confere fontes na web** e **raciocina antes de responder** muda a qualidade do plano ao longo das rodadas? Ou os agentes só passam a concordar e a se repetir (convergência complacente)?

Este é o artefato `arn·c` da disciplina. O relatório técnico (`arn·p`) fica em [`article/report-arena.tex`](../../article/report-arena.tex).

## O que tem aqui

| arquivo | o que faz |
| --- | --- |
| `arena.py` | Orquestrador: loop de rodadas, protocolo de comunicação, busca, gravação em JSON, `--print-spec` |
| `agents.py` | Agentes: papéis, prompts de sistema, temperatura, contexto, busca, raciocínio; as 7 alavancas |
| `llm_clients.py` | Clientes Gemini (remoto, com *thinking*) e Ollama (local, SLM), com latência e tokens |
| `search.py` | Busca na web em tempo de execução (DuckDuckGo via `ddgs`, sem chave) |
| `analyze.py` | Lê as execuções salvas e gera as tabelas de notas, latência, tokens e buscas do relatório |
| `arena_streamlit.py` | Interface para rodar ao vivo e navegar pelas execuções salvas |
| `PROMPTS.md` | Especificação dos prompts e parâmetros, **gerada** de `agents.py` |
| `resultados/` | Tabelas geradas por `analyze.py`, versionadas para o relatório |

## Convenções

- Os dados brutos de cada execução ficam em `outputs/experiments/<modo>_<variante>_<data>/` (fora do git): `run_config.json`, `rodada_XX.json`, `all_rounds.json`.
- O que entra no relatório sai de `analyze.py`, nunca de cópia à mão.
- Mudou um prompt ou parâmetro em `agents.py`? Gere de novo o `PROMPTS.md`.
- Chave do Gemini em `.env` na raiz (`GEMINI_API_KEY`), nunca no código.
