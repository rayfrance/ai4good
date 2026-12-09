"""Gera os 5 slides do seminário · iteração 3, como vai ser o teste (sem3).

Mesmas regras do sem2 (tools/build_sem2_pptx.py): 1 ideia por slide, nenhum
parágrafo, a fala é da autora e as notas só dizem de onde vem cada número.
Todos os números vêm de va2/sem3.md. O texto da autora (frase 2 e a regra
passou / caiu / inconclusivo) é LIDO de va2/sem3.md; enquanto houver
"[sua escrita]", o slide mostra uma caixa de espaço reservado e o script
avisa. Nada desse texto é gerado ou parafraseado aqui.

Uso:  python tools/build_sem3_pptx.py
Saída: outputs/sem3_teste.pptx
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from pptx import Presentation  # noqa: E402
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN  # noqa: E402
from pptx.util import Inches  # noqa: E402

from build_sem2_pptx import (  # noqa: E402
    ACCENT, BG, CARD, CARD_ERR, CARD_OK, FG, H, MUTED, TRACK, W, WARN,
    box, footer, kicker, new_slide, text, title,
)

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'va2' / 'sem3.md'
OUT = ROOT / 'outputs' / 'sem3_teste.pptx'

MX = Inches(0.7)
CW = W - 2 * MX
PLACEHOLDER = '[sua escrita]'
FOOT = 'sem3 · Rayane · como vai ser o teste'


# ------------------------------------------------------------------ leitura
def parse_sem3() -> dict:
    """Lê frase 2 e as três células da regra. Valor None = ainda não escrito."""
    lines = SRC.read_text(encoding='utf-8').splitlines()
    out: dict = {'frase2': None, 'passou': None, 'caiu': None, 'inconclusivo': None}

    for ln in lines:
        if ln.startswith('2. **o que quero mostrar:**'):
            rest = ln.split(':**', 1)[1].strip()
            if PLACEHOLDER not in rest:
                rest = re.sub(r'\s*\*[^*]+\*\s*$', '', rest).strip()  # tira a dica em itálico
                out['frase2'] = rest or None
            break

    for ln in lines:
        m = re.match(r'^\|\s*\*\*(passou|caiu|inconclusivo)\*\*\s*\|\s*(.*?)\s*\|\s*$', ln)
        if m:
            cell = m.group(2).strip()
            out[m.group(1)] = None if (PLACEHOLDER in cell or not cell) else cell
    return out


# ------------------------------------------------------------------ helpers
def placeholder(slide, label, left, top, w, h, size=18):
    """Caixa tracejada-visível de espaço reservado (texto da autora pendente)."""
    box(slide, left, top, w, h, CARD_ERR, WARN)
    text(slide, label, left + Inches(0.2), top, w - Inches(0.4), h, size, WARN,
         bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def arrow(slide, x, y, w, h=Inches(0.4), ch='↓', size=22):
    text(slide, ch, x, y, w, h, size, MUTED, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def centered(slide, label, x, y, w, h, size, color=FG, bold=False):
    text(slide, label, x, y, w, h, size, color, bold=bold, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE)


# ------------------------------------------------------------------- build
def build() -> None:
    sys.stdout.reconfigure(encoding='utf-8')
    data = parse_sem3()
    missing = []

    prs = Presentation()
    prs.slide_width, prs.slide_height = W, H

    # ------------------------------------------------------ 1 · o competidor
    s = new_slide(
        prs,
        'Fonte: Balepur et al., "(Im)Paired Programming", arXiv 2607.26375 (preprint de 29/07/2026), '
        'resumida em va2/sem3.md, slide 1.\n'
        '0,630 e 0,860: pergunta sobre o propósito de um trecho (raciocínio), Tabela 7, Apêndice A.9.2; p = 0,004.\n'
        '54 estudantes (59 recrutados, 5 cortados nas checagens de atenção): Seção 3.5. '
        'Sorteio entre 2 condições, GPT-4.1 nas duas, site em 50 min: Seção 3.2.\n'
        'Ressalvas: o artigo não diz se o "±" é desvio ou erro padrão, nem quantos ficaram em cada condição. '
        'A medida dele (múltipla escolha) não é a minha; o número mostra o tamanho do problema, '
        'não a linha que eu preciso bater.',
    )
    kicker(s, 'o competidor · o jeito de hoje')
    title(s, '(Im)Paired Programming, 2026')

    cw, gap, top, ch = Inches(5.85), Inches(0.5), Inches(2.1), Inches(2.9)
    cards = [
        ('agente que edita o código', '0,630', CARD_ERR, WARN, WARN),
        ('chatbot que dá trechos', '0,860', CARD_OK, ACCENT, ACCENT),
    ]
    for i, (lab, num, fill, border, col) in enumerate(cards):
        x = MX + i * (cw + gap)
        box(s, x, top, cw, ch, fill, border)
        text(s, lab, x + Inches(0.4), top + Inches(0.3), cw - Inches(0.8), Inches(0.5), 20, col, bold=True)
        text(s, num, x + Inches(0.4), top + Inches(0.95), cw - Inches(0.8), Inches(1.5), 80, FG, bold=True)
    text(s, "acerto em 'qual o propósito deste trecho'", MX, Inches(5.15), CW, Inches(0.45), 20, FG,
         align=PP_ALIGN.CENTER)
    text(s, 'p = 0,004 · Tabela 7', MX, Inches(5.65), CW, Inches(0.4), 16, MUTED, align=PP_ALIGN.CENTER)
    text(s, '54 estudantes de computação · sorteio entre 2 condições · GPT-4.1 · site em 50 min',
         MX, Inches(6.2), CW, Inches(0.4), 16, MUTED, align=PP_ALIGN.CENTER)
    footer(s, FOOT + ' · arxiv.org/abs/2607.26375')

    # ------------------------------------------------ 2 · o que quero mostrar
    s = new_slide(
        prs,
        'Frase e regra: texto da Rayane, lido de va2/sem3.md (frase 2 e tabela "a regra, decidida antes"); '
        'nada aqui foi escrito pelo script.\n'
        'Medida: va2/sem3.md, slide 2: 4 perguntas sobre o código e 1 extensão pequena, de 0 a 10, '
        'gabarito escrito antes (detalhe em va2/sem3-kit.md). Sem IA durante o questionário.',
    )
    kicker(s, 'o que quero mostrar')
    title(s, 'a frase e o número que decide')

    if data['frase2']:
        text(s, data['frase2'], MX, Inches(1.95), CW, Inches(1.7), 28, FG, bold=True,
             anchor=MSO_ANCHOR.MIDDLE)
    else:
        missing.append('frase 2 (o que quero mostrar)')
        placeholder(s, 'frase 2 · escrita pela Rayane', MX, Inches(1.95), CW, Inches(1.7), 28)

    cw2, g2, top2, ch2 = Inches(3.7), Inches(0.5), Inches(3.95), Inches(1.8)
    regra = [
        ('passou', ACCENT, CARD_OK), ('caiu', WARN, CARD_ERR), ('inconclusivo', MUTED, CARD),
    ]
    for i, (key, col, fill) in enumerate(regra):
        x = MX + i * (cw2 + g2)
        box(s, x, top2, cw2, ch2, fill, col)
        text(s, key, x + Inches(0.3), top2 + Inches(0.15), cw2 - Inches(0.6), Inches(0.4), 16, col, bold=True)
        if data[key]:
            text(s, data[key], x + Inches(0.3), top2 + Inches(0.6), cw2 - Inches(0.6), Inches(1.1),
                 16, FG)
        else:
            missing.append(f'regra · {key}')
            text(s, 'regra · escrita pela Rayane', x + Inches(0.3), top2 + Inches(0.6),
                 cw2 - Inches(0.6), Inches(1.1), 16, WARN, bold=True, anchor=MSO_ANCHOR.MIDDLE)

    text(s, 'medida: entender o código do agente · sem IA · 4 perguntas + 1 extensão · 0 a 10 · gabarito antes',
         MX, Inches(6.1), CW, Inches(0.45), 16, MUTED)
    footer(s, FOOT)

    # ------------------------------------------------------ 3 · a comparação
    s = new_slide(
        prs,
        'Fonte: va2/sem3.md, slide 3 (quem entra, condições, o que fica igual, gabarito) e va2/sem3-kit.md '
        '(sorteio com semente fixa, ficha da correção às cegas). Os 8 min e a escala 0 a 10 vêm do mesmo arquivo. '
        'Não há números de resultado: o teste roda em 25/11.',
    )
    kicker(s, 'a comparação')
    title(s, 'as duas condições, lado a lado')

    lw = Inches(8.7)  # largura da coluna do esquema
    cx = MX + lw / 2
    box(s, MX, Inches(1.85), lw, Inches(0.65), CARD, MUTED)
    centered(s, 'o mesmo código, escrito por um agente', MX, Inches(1.85), lw, Inches(0.65), 20, FG, True)

    colw, cg = Inches(4.15), Inches(0.4)
    for i, (lab, fill, col) in enumerate([
        ('A · Luzia: você explica, ela pergunta (8 min)', CARD_OK, ACCENT),
        ('B · agente explica: você lê e pergunta (8 min)', CARD, MUTED),
    ]):
        x = MX + i * (colw + cg)
        arrow(s, x, Inches(2.5), colw, Inches(0.4))
        box(s, x, Inches(2.9), colw, Inches(1.1), fill, col)
        centered(s, lab, x + Inches(0.2), Inches(2.9), colw - Inches(0.4), Inches(1.1), 18, FG, True)
        arrow(s, x, Inches(4.0), colw, Inches(0.5))

    box(s, MX, Inches(4.5), lw, Inches(0.65), CARD, MUTED)
    centered(s, 'o mesmo questionário, sem IA (0–10)', MX, Inches(4.5), lw, Inches(0.65), 20, FG, True)
    arrow(s, MX, Inches(5.15), lw, Inches(0.4))
    box(s, MX, Inches(5.55), lw, Inches(0.65), CARD, MUTED)
    centered(s, 'correção às cegas · gabarito', MX, Inches(5.55), lw, Inches(0.65), 20, FG, True)

    sx = MX + lw + Inches(0.4)
    sw = W - MX - sx
    box(s, sx, Inches(1.85), sw, Inches(4.35), CARD_OK, ACCENT)
    text(s, 'igual nas duas', sx + Inches(0.3), Inches(2.05), sw - Inches(0.6), Inches(0.4), 15, ACCENT, bold=True)
    text(s, 'código\nmodelo\n8 min\nquestionário\ncorreção', sx + Inches(0.3), Inches(2.6),
         sw - Inches(0.6), Inches(3.4), 20, FG)

    text(s, 'colegas voluntários · condição por sorteio', MX, Inches(6.35), CW, Inches(0.4), 16, MUTED)
    footer(s, FOOT)

    # ------------------------------------------------- 4 · caminho até o pitch
    s = new_slide(
        prs,
        'Fonte: va2/sem3.md, slide 4 (calendário e plano B). O ensaio de 18/11 e o resultado de 02/12 ainda não existem; '
        'as datas são plano, não fato. O kit e a tabela em branco estão em va2/sem3-kit.md e outputs/sem3/tabela.csv.',
    )
    kicker(s, 'o caminho até o pitch')
    title(s, 'de hoje até a tabela no pitch')

    steps = [('18/11', 'regra + ensaio'), ('25/11', 'execução em sala'),
             ('27/11', 'correção às cegas'), ('02/12', 'tabela no pitch')]
    line_y = Inches(3.0)
    n = len(steps)
    slot = CW / n
    box(s, MX + slot / 2, line_y - Inches(0.03), slot * (n - 1), Inches(0.06), TRACK, radius=0.5)
    d = Inches(0.36)
    for i, (date, lab) in enumerate(steps):
        cxi = MX + slot * i + slot / 2
        last = i == n - 1
        dot = box(s, int(cxi - d / 2), int(line_y - d / 2), d, d, ACCENT if last else MUTED, radius=0.5)
        centered(s, date, int(cxi - slot / 2), Inches(2.0), int(slot), Inches(0.6), 30,
                 ACCENT if last else FG, True)
        centered(s, lab, int(cxi - slot / 2) + Inches(0.1), Inches(3.4), int(slot) - Inches(0.2),
                 Inches(0.9), 18, MUTED)

    box(s, MX, Inches(4.9), CW, Inches(1.6), CARD, WARN)
    text(s, 'plano B', MX + Inches(0.35), Inches(5.0), Inches(3), Inches(0.4), 15, WARN, bold=True)
    text(s, 'rede caiu → as 2 condições no mesmo provedor alternativo\npoucas pessoas → inconclusivo',
         MX + Inches(0.35), Inches(5.5), CW - Inches(0.7), Inches(0.9), 20, FG)
    footer(s, FOOT)

    # --------------------------------------------------- 5 · o que responde
    s = new_slide(
        prs,
        'Fonte: va2/sem3.md, slide 5 (fecho opcional): o que o teste responde e o que não responde. '
        'Sem números neste slide. A fala é da Rayane.',
    )
    kicker(s, 'o que o teste responde')
    title(s, 'o que sai do dia 25 e o que não sai')

    cw5, g5, top5, ch5 = Inches(5.85), Inches(0.5), Inches(2.2), Inches(3.6)
    for i, (head, body, fill, border, col) in enumerate([
        ('responde', 'explicar com a Luzia faz entender mais do que ler a explicação do agente?',
         CARD_OK, ACCENT, ACCENT),
        ('não responde', 'o plugin inteiro em semanas de uso · pessoas fora da turma',
         CARD_ERR, WARN, WARN),
    ]):
        x = MX + i * (cw5 + g5)
        box(s, x, top5, cw5, ch5, fill, border)
        text(s, head, x + Inches(0.4), top5 + Inches(0.3), cw5 - Inches(0.8), Inches(0.5), 20, col, bold=True)
        text(s, body, x + Inches(0.4), top5 + Inches(1.0), cw5 - Inches(0.8), Inches(2.4), 26, FG, bold=True)
    footer(s, FOOT)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUT)
    print(f'{len(prs.slides)} slides gerados em {OUT}')
    if missing:
        print('WARNING: texto da Rayane ainda não escrito em va2/sem3.md (placeholders nos slides): '
              + '; '.join(missing))


if __name__ == '__main__':
    build()
