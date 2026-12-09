# piloto do exp · resultado gerado por `tools/piloto_exp.py analisar`

execuções por condição: A 3, C 3, D 3 · skills em A: 28

| medida | valor | regra (commitada antes) | veredito |
|:--|--:|:--|:--|
| ruído entre execuções de A (média de \|Δ\| por skill) | 0,00 | inconclusivo se ≥ 1,00 | — |
| H1 · Δ A→C, sem currículo (9 skills comuns) | 0,00 | passa se ≤ ruído + 0,50 = 0,50 | **passou** |
| H2 · Δ A→D, sem histórico das IAs (7 skills comuns) | 0,43 | passa se > ruído + 0,50 = 0,50 | **caiu** |
| H3 · skills de A com evidência só em fonte estática | 1/28 = 0,04 | passa se ≤ 0,10 | **passou** |

## níveis sugeridos por skill (média das execuções, escala 0–5)

| skill | A | C | D |
|:--|--:|--:|--:|
| .net | — | — | 3,00 (n=1) |
| arquitetura de software | 2,00 (n=1) | 2,00 (n=2) | — |
| arquitetura em camadas | — | — | 2,00 (n=1) |
| asp.net mvc | 3,00 (n=2) | 3,00 (n=3) | 3,00 (n=2) |
| c# | 3,00 (n=2) | 3,00 (n=3) | 3,00 (n=2) |
| c# .net | 3,00 (n=1) | — | — |
| clean architecture | — | — | 2,00 (n=2) |
| clean code | 3,00 (n=3) | 3,00 (n=3) | — |
| code review | — | 3,00 (n=1) | — |
| controle de versao | 3,00 (n=1) | — | — |
| entity framework | 2,00 (n=2) | 2,00 (n=2) | — |
| git | 3,00 (n=2) | 3,00 (n=2) | 3,00 (n=1) |
| javascript | 3,00 (n=3) | 2,00 (n=1) | 2,33 (n=3) |
| programacao agentica | 3,00 (n=3) | 3,00 (n=3) | 2,67 (n=3) |
| refatoracao | — | — | 3,00 (n=2) |
| revisao de codigo | 3,00 (n=2) | 3,00 (n=2) | 2,00 (n=3) |
| sql | 3,00 (n=2) | 3,00 (n=3) | 2,67 (n=3) |
| sql server | 3,00 (n=1) | — | — |
| testes automatizados | 2,00 (n=3) | 2,00 (n=3) | 1,33 (n=3) |
