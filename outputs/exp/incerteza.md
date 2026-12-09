# incerteza do piloto · gerado por `tools/incerteza_exp.py`

Análise **posterior** ao resultado, não pré-registrada; não muda os vereditos de `piloto-resultado.md`.

| medida | n | valor | IC 95% | método |
|:--|--:|--:|:--|:--|
| H1 · Δ A→C, sem currículo | 9 skills | 0,00 | [0,00; 0,00] | bootstrap sobre as skills |
| H2 · Δ A→D, sem histórico das IAs | 7 skills | 0,43 | [0,19; 0,67] | bootstrap sobre as skills |
| H3 · fração só com fonte estática | 28 linhas skill × execução de A | 1/28 = 0,04 | [0,01; 0,18] | Wilson |

Execuções por condição: A 3, C 3, D 3. Bootstrap com 10000 reamostragens, semente 20261209.
Leitura: com 7 a 9 skills e 3 execuções por condição, os intervalos são largos; o piloto mostra direção, não tamanho de efeito.
