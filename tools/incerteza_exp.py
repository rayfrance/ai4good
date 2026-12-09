"""Incerteza do piloto do exp, calculada DEPOIS do resultado (análise posterior, não pré-registrada).

Não muda nenhum veredito de `tools/piloto_exp.py analisar`: só mostra quanto o número poderia variar.
- Δ A→C e Δ A→D: bootstrap sobre as skills comuns (10.000 reamostragens, semente fixa), IC de 95% por percentis.
- H3 (fração de skills de A com evidência só em fonte estática): intervalo de Wilson de 95%.

Uso:  python tools/incerteza_exp.py      # lê outputs/exp/piloto.csv -> outputs/exp/incerteza.md
"""

from __future__ import annotations

import csv
import math
import random
import sys
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
SAIDA = ROOT / 'outputs' / 'exp'
REAMOSTRAS = 10_000
SEMENTE = 20261209


def carregar():
    with open(SAIDA / 'piloto.csv', encoding='utf-8') as f:
        linhas = [r for r in csv.DictReader(f) if r['luzia_sugere'] not in ('', 'None')]
    por: dict[tuple[str, str], list[float]] = {}
    for r in linhas:
        por.setdefault((r['condicao'], r['skill']), []).append(float(r['luzia_sugere']))
    return linhas, por


def skills(por, cond, runs):  # mesma regra do piloto_exp.py: presente em pelo menos 2 execuções
    return {s for (c, s), v in por.items() if c == cond and len(v) >= min(2, runs)}


def bootstrap(difs: list[float], rng: random.Random) -> tuple[float, float]:
    medias = sorted(mean(rng.choices(difs, k=len(difs))) for _ in range(REAMOSTRAS))
    return medias[int(0.025 * REAMOSTRAS)], medias[int(0.975 * REAMOSTRAS) - 1]


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    p = k / n
    centro = (p + z * z / (2 * n)) / (1 + z * z / n)
    meia = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0.0, centro - meia), min(1.0, centro + meia)


def main() -> int:
    sys.stdout.reconfigure(encoding='utf-8')
    linhas, por = carregar()
    runs = {c: len({r['execucao'] for r in linhas if r['condicao'] == c}) for c in 'ACD'}
    rng = random.Random(SEMENTE)
    f = lambda x: f'{x:.2f}'.replace('.', ',')
    out = ['# incerteza do piloto · gerado por `tools/incerteza_exp.py`', '',
           'Análise **posterior** ao resultado, não pré-registrada; não muda os vereditos de `piloto-resultado.md`.', '',
           '| medida | n | valor | IC 95% | método |', '|:--|--:|--:|:--|:--|']
    for cond, rotulo in (('C', 'H1 · Δ A→C, sem currículo'), ('D', 'H2 · Δ A→D, sem histórico das IAs')):
        comuns = sorted(skills(por, 'A', runs['A']) & skills(por, cond, runs[cond]))
        difs = [abs(mean(por[('A', s)]) - mean(por[(cond, s)])) for s in comuns]
        lo, hi = bootstrap(difs, rng)
        out.append(f'| {rotulo} | {len(comuns)} skills | {f(mean(difs))} | [{f(lo)}; {f(hi)}] | bootstrap sobre as skills |')
    a = [r for r in linhas if r['condicao'] == 'A']
    k = sum(1 for r in a if r['cita_estatica'] == '1' and r['cita_viva'] == '0')
    lo, hi = wilson(k, len(a))
    out.append(f'| H3 · fração só com fonte estática | {len(a)} linhas skill × execução de A | {k}/{len(a)} = {f(k / len(a))} | '
               f'[{f(lo)}; {f(hi)}] | Wilson |')
    out += ['', f'Execuções por condição: A {runs["A"]}, C {runs["C"]}, D {runs["D"]}. '
            f'Bootstrap com {REAMOSTRAS} reamostragens, semente {SEMENTE}.',
            'Leitura: com 7 a 9 skills e 3 execuções por condição, os intervalos são largos; o piloto mostra direção, '
            'não tamanho de efeito.']
    texto = '\n'.join(out) + '\n'
    (SAIDA / 'incerteza.md').write_text(texto, encoding='utf-8')
    print(texto)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
