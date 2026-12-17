# Resumo quantitativo das execuções da arena

> Gerado automaticamente por `code/arena/analyze.py` em 2026-12-16 18:31.
> Custo real pago = **US\$ 0,00** (cota gratuita Google AI Studio + Ollama local). Custo de referência estimado/medido com tabela Gemini Flash-Lite (US\$ 0.10/1M entrada, US\$ 0.40/1M saída+thinking; câmbio R\$ 5.80/USD).

## 1. Visão geral por execução

| execução | regime | modo | rodadas | interações | duração total | média/rodada | chars totais | chars/fala | modelos |
|:--|:--|:--|--:|--:|--:|--:|--:|--:|:--|
| `dystopia_rapida_20261001_120040` | v1-remoto | dystopia (rapida) | 20 | 80 | 16090 s (estimado (delta timestamps)) | 80.8 s | 433154 | 5414 | gemini-2.5-flash, gemini-3.5-flash-lite |
| `dystopia_rapida_20261009_184558` | v2-hibrido-local | dystopia (rapida) | 20 | 80 | 5384 s (estimado (delta timestamps)) | 283.3 s | 242363 | 3030 | gemini-3.5-flash-lite, qwen2.5:1.5b |
| `dystopia_rapida_20261216_181924` | v3-instrumentado | dystopia (rapida) | 7 | 28 | 643 s (medido (round_seconds)) | 91.8 s | 116150 | 4148 | gemini-3.5-flash-lite |
| `utopia_silenciosa_20261001_163031` | v1-remoto | utopia (silenciosa) | 20 | 80 | 1454 s (estimado (delta timestamps)) | 76.5 s | 373412 | 4668 | gemini-2.5-flash, gemini-3.5-flash-lite |
| `utopia_silenciosa_20261009_201807` | v2-hibrido-local | utopia (silenciosa) | 17 | 68 | 311258 s (estimado (delta timestamps)) | 202.9 s | 188043 | 2765 | gemini-3.5-flash-lite, qwen2.5:1.5b |
| `utopia_silenciosa_20261216_180814` | v3-instrumentado | utopia (silenciosa) | 7 | 28 | 647 s (medido (round_seconds)) | 92.4 s | 114601 | 4093 | gemini-2.5-flash, gemini-3.5-flash-lite |

## 2. Qualidade (notas do Crítico e do Sintetizador)

| execução | regime | criat. crítico | plaus. crítico | n crítico | média veredito (a–f) | n sint. | (a) lóg. | (b) dad. | (c) esp. | (d) fon. | (e) rob. | (f) cria. |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| `dystopia_rapida_20261001_120040` | v1-remoto | 7.67 | 3.50 | 9 | — | 0 | — | — | — | — | — | — |
| `dystopia_rapida_20261009_184558` | v2-hibrido-local | 4.97 | 2.13 | 15 | 2.09 | 18 | 2.39 | 1.17 | 2.11 | 0.78 | 2.00 | 4.11 |
| `dystopia_rapida_20261216_181924` | v3-instrumentado | 8.57 | 2.86 | 7 | 7.64 | 7 | 7.71 | 7.00 | 7.43 | 7.14 | 7.57 | 9.00 |
| `utopia_silenciosa_20261001_163031` | v1-remoto | 8.82 | 2.47 | 17 | — | 0 | — | — | — | — | — | — |
| `utopia_silenciosa_20261009_201807` | v2-hibrido-local | 5.06 | 1.56 | 16 | 2.20 | 17 | 2.59 | 1.59 | 2.76 | 1.24 | 1.06 | 3.94 |
| `utopia_silenciosa_20261216_180814` | v3-instrumentado | 8.00 | 3.00 | 7 | 7.12 | 7 | 7.29 | 6.86 | 6.71 | 6.43 | 6.86 | 8.57 |

## 3. Métricas operacionais (tokens, busca, raciocínio e custo de referência)

| execução | tokens entrada | tokens saída | tokens thinking | origem tokens | consultas web | URLs únicas | % falas c/ thinking (papéis c/ thinking) | custo ref. (USD / BRL) |
|:--|--:|--:|--:|:--|--:|--:|--:|--:|
| `dystopia_rapida_20261001_120040` | — | — | — | estimado (~4 chars/token) | 0 | 0 | 0.0% (0.0% tok / 0.0% texto) | US\$ 0.0563 / R\$ 0.3265 |
| `dystopia_rapida_20261009_184558` | — | — | — | estimado (~4 chars/token) | 0 | 0 | 0.0% (0.0% tok / 0.0% texto) | US\$ 0.0194 / R\$ 0.1125 |
| `dystopia_rapida_20261216_181924` | 80932 | 30577 | 14652 | medido (usage_metadata) | 28 | 62 | 50.0% (100.0% tok / 92.9% texto) | US\$ 0.0262 / R\$ 0.1520 |
| `utopia_silenciosa_20261001_163031` | — | — | — | estimado (~4 chars/token) | 0 | 0 | 0.0% (0.0% tok / 0.0% texto) | US\$ 0.0485 / R\$ 0.2813 |
| `utopia_silenciosa_20261009_201807` | — | — | — | estimado (~4 chars/token) | 0 | 0 | 0.0% (0.0% tok / 0.0% texto) | US\$ 0.0169 / R\$ 0.0980 |
| `utopia_silenciosa_20261216_180814` | 77120 | 30000 | 15463 | medido (usage_metadata) | 28 | 71 | 50.0% (100.0% tok / 71.4% texto) | US\$ 0.0259 / R\$ 0.1502 |

## 4. Latência média por papel e detalhe das rodadas v3

- **`dystopia_rapida_20261216_181924`** — latência média (s): proposta=7.4, crítica=17.34, revisão=8.75, síntese=12.78
- **`utopia_silenciosa_20261216_180814`** — latência média (s): proposta=7.23, crítica=12.22, revisão=6.23, síntese=10.17

| execução | rodada | alavanca | duração (s) | chars | hits busca | tokens in/out/think | média (a–f) | criat./plaus. crítico |
|:--|--:|:--|--:|--:|--:|:--|--:|--:|
| `dystopia_rapida_20261216_181924` | 1 | inverter um componente | 67.3 | 17087 | 12 | 10649/4444/2117 | 8.17 | 8.0/2.0 |
| `dystopia_rapida_20261216_181924` | 2 | trocar a persona | 91.1 | 17760 | 9 | 11523/4684/2631 | 7.00 | 9.0/3.0 |
| `dystopia_rapida_20261216_181924` | 3 | juntar pontos não-usuais | 94.2 | 15923 | 12 | 11222/4089/2030 | 7.83 | 8.0/2.0 |
| `dystopia_rapida_20261216_181924` | 4 | inverter o objetivo | 90.9 | 15582 | 10 | 10630/4034/1951 | 8.17 | 9.0/4.0 |
| `dystopia_rapida_20261216_181924` | 5 | restrição dura como motor | 86.6 | 16438 | 12 | 13732/4389/1773 | 7.00 | 9.0/3.0 |
| `dystopia_rapida_20261216_181924` | 6 | trocar quem faz o trabalho | 127.4 | 15894 | 9 | 11180/4294/2374 | 7.50 | 8.0/3.0 |
| `dystopia_rapida_20261216_181924` | 7 | mudar o momento | 85.3 | 17466 | 12 | 11996/4643/1776 | 7.83 | 9.0/3.0 |
| `utopia_silenciosa_20261216_180814` | 1 | inverter um componente | 94.2 | 19434 | 12 | 11671/4957/2550 | 5.17 | 8.0/2.0 |
| `utopia_silenciosa_20261216_180814` | 2 | trocar a persona | 144.3 | 16957 | 9 | 10598/4366/1799 | 6.50 | 8.0/3.0 |
| `utopia_silenciosa_20261216_180814` | 3 | juntar pontos não-usuais | 76.9 | 16517 | 12 | 11363/4353/2254 | 7.50 | 9.0/3.0 |
| `utopia_silenciosa_20261216_180814` | 4 | inverter o objetivo | 52.9 | 16702 | 12 | 11516/4391/2510 | 8.00 | 6.0/4.0 |
| `utopia_silenciosa_20261216_180814` | 5 | restrição dura como motor | 98.1 | 14862 | 12 | 10529/3948/2041 | 8.00 | 8.0/4.0 |
| `utopia_silenciosa_20261216_180814` | 6 | trocar quem faz o trabalho | 100.8 | 16093 | 12 | 11272/4214/1677 | 7.83 | 9.0/3.0 |
| `utopia_silenciosa_20261216_180814` | 7 | mudar o momento | 79.5 | 14036 | 9 | 10171/3771/2632 | 6.83 | 8.0/2.0 |
