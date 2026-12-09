"""Piloto do exp (va2/exp.md): a triagem da Luzia v0.5.1 muda os níveis quando tiramos uma fonte?

Condições (decididas e commitadas antes de rodar):
  A  completa: currículo + GitHub + commits + histórico das IAs (como a autora usa)
  C  sem currículo (fonte estática): pela regra de ouro, os níveis não deveriam mudar além do ruído
  D  sem histórico das IAs (memória viva): controle positivo, os níveis deveriam mudar

Cada execução roda numa CÓPIA de ~/.luzia (a pasta real não é lida pelo modelo nem alterada).
No repositório ficam só números e nomes genéricos de skill; evidências em texto ficam fora.

Uso:
  python tools/piloto_exp.py preparar A 1          # cria a cópia e imprime o caminho
  python tools/piloto_exp.py extrair               # lê as respostas das cópias -> outputs/exp/piloto.csv
  python tools/piloto_exp.py analisar              # aplica as regras do exp.md -> outputs/exp/piloto-resultado.md
"""

from __future__ import annotations

import csv
import itertools
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
SAIDA = ROOT / 'outputs' / 'exp'
COPIAS = Path.home() / '.luzia-piloto'           # fora de qualquer git; apagada no fim
CONDICOES = {'A': 'completa', 'C': 'sem currículo', 'D': 'sem histórico das IAs'}

# regras fixadas antes do piloto (va2/exp.md, § 2)
MARGEM = 0.5          # pontos na escala 0–5 acima do ruído
RUIDO_MAX = 1.0       # ruído de A a partir do qual o piloto não distingue nada
MIN_SKILLS = 4        # skills comuns mínimas para comparar duas condições
LIMIAR_ESTATICA = 0.10

ESTATICA = re.compile(r'curr[ií]cul|\bcv\b|linkedin|vault|anota[cç]|notas? de estudo|cap[ií]tulo', re.I)
VIVA = re.compile(r'commit|sess[aã]o|sess[oõ]es|prompt|hist[oó]rico|claude|codex|pull request|\bprs?\b|\bmerge', re.I)


def norm(nome: str) -> str:
    s = unicodedata.normalize('NFKD', nome).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9#+.]+', ' ', s).strip()


def preparar(cond: str, run: int) -> Path:
    dest = COPIAS / f'{cond}{run}'
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(Path.home() / '.luzia', dest,
                    ignore=shutil.ignore_patterns('painel.json', 'agente', 'runs.jsonl', 'saida-*.txt', '*.log'))
    ent = json.loads((dest / 'entrada.json').read_text(encoding='utf-8'))
    if cond == 'C':
        ent['cv_pdf'] = ''
        ent['linkedin_pdf'] = ''
    elif cond == 'D':
        ent['incluir_historico_ia'] = False
    (dest / 'entrada.json').write_text(json.dumps(ent, ensure_ascii=False, indent=1), encoding='utf-8')
    return dest


def respostas_com_skills(copia: Path):
    for f in sorted((copia / 'agente').rglob('*.resposta.json')):
        try:
            d = json.loads(f.read_text(encoding='utf-8'))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if isinstance(d, dict) and isinstance(d.get('skills'), list):
            yield d


def extrair() -> list[dict]:
    linhas = []
    for copia in sorted(COPIAS.glob('[ACD][0-9]*')):
        cond, run = copia.name[0], int(copia.name[1:])
        resp = list(respostas_com_skills(copia))
        if not resp:
            print(f'{copia.name}: sem resposta de triagem', file=sys.stderr)
            continue
        for s in resp[-1]['skills']:
            ev = str(s.get('evidencia') or '')
            linhas.append({'condicao': cond, 'execucao': run, 'skill': norm(str(s.get('nome', ''))),
                           'luzia_sugere': s.get('luzia_sugere'), 'alvo': s.get('alvo'),
                           'cita_estatica': int(bool(ESTATICA.search(ev))), 'cita_viva': int(bool(VIVA.search(ev)))})
    SAIDA.mkdir(parents=True, exist_ok=True)
    with open(SAIDA / 'piloto.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)
    print(f'{len(linhas)} linhas em outputs/exp/piloto.csv')
    return linhas


def analisar() -> str:
    with open(SAIDA / 'piloto.csv', encoding='utf-8') as f:
        linhas = [r for r in csv.DictReader(f) if r['luzia_sugere'] not in ('', 'None')]
    por = {}  # (cond, skill) -> [valores por execução]
    for r in linhas:
        por.setdefault((r['condicao'], r['skill']), []).append(float(r['luzia_sugere']))
    runs = {c: len({r['execucao'] for r in linhas if r['condicao'] == c}) for c in CONDICOES}

    def skills(c, minimo=2):  # skill presente em pelo menos 2 execuções da condição
        return {s for (cc, s), v in por.items() if cc == c and len(v) >= min(minimo, runs[c])}

    ruidos = [mean(abs(a - b) for a, b in itertools.combinations(v, 2))
              for (c, s), v in por.items() if c == 'A' and len(v) >= 2]
    ruido = mean(ruidos) if ruidos else float('nan')

    def delta(c):
        comuns = sorted(skills('A') & skills(c))
        if len(comuns) < MIN_SKILLS:
            return None, comuns
        return mean(abs(mean(por[('A', s)]) - mean(por[(c, s)])) for s in comuns), comuns

    d_c, com_c = delta('C')
    d_d, com_d = delta('D')
    a = [r for r in linhas if r['condicao'] == 'A']
    so_estatica = sum(1 for r in a if r['cita_estatica'] == '1' and r['cita_viva'] == '0')
    frac = so_estatica / len(a) if a else float('nan')

    def veredito(d, deve_mudar):
        if d is None or ruido != ruido or ruido >= RUIDO_MAX:
            return 'inconclusivo'
        mudou = d > ruido + MARGEM
        return 'passou' if mudou == deve_mudar else 'caiu'

    v1, v2 = veredito(d_c, False), veredito(d_d, True)
    v3 = 'passou' if frac <= LIMIAR_ESTATICA else 'caiu'
    f = lambda x: '—' if x is None or x != x else f'{x:.2f}'.replace('.', ',')
    out = [
        '# piloto do exp · resultado gerado por `tools/piloto_exp.py analisar`', '',
        f'execuções por condição: A {runs["A"]}, C {runs["C"]}, D {runs["D"]} · skills em A: {len(a)}', '',
        '| medida | valor | regra (commitada antes) | veredito |', '|:--|--:|:--|:--|',
        f'| ruído entre execuções de A (média de \\|Δ\\| por skill) | {f(ruido)} | inconclusivo se ≥ {f(RUIDO_MAX)} | — |',
        f'| H1 · Δ A→C, sem currículo ({len(com_c)} skills comuns) | {f(d_c)} | passa se ≤ ruído + {f(MARGEM)} = {f(ruido + MARGEM)} | **{v1}** |',
        f'| H2 · Δ A→D, sem histórico das IAs ({len(com_d)} skills comuns) | {f(d_d)} | passa se > ruído + {f(MARGEM)} = {f(ruido + MARGEM)} | **{v2}** |',
        f'| H3 · skills de A com evidência só em fonte estática | {so_estatica}/{len(a)} = {f(frac)} | passa se ≤ {f(LIMIAR_ESTATICA)} | **{v3}** |',
        '', '## níveis sugeridos por skill (média das execuções, escala 0–5)', '',
        '| skill | A | C | D |', '|:--|--:|--:|--:|',
    ]
    for s in sorted({s for (_, s) in por}):
        out.append(f'| {s} | ' + ' | '.join(f(mean(por[(c, s)])) + f' (n={len(por[(c, s)])})' if (c, s) in por else '—'
                                           for c in 'ACD') + ' |')
    texto = '\n'.join(out) + '\n'
    (SAIDA / 'piloto-resultado.md').write_text(texto, encoding='utf-8')
    print(texto)
    return texto


def main() -> int:
    sys.stdout.reconfigure(encoding='utf-8')
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'preparar':
        print(preparar(sys.argv[2], int(sys.argv[3])))
    elif cmd == 'extrair':
        extrair()
    elif cmd == 'analisar':
        analisar()
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
