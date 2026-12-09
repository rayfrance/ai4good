"""Gera o deck da banca (demonstração da Luzia, 09/12/2026) em HTML e PDF.

Regras: o deck se lê sozinho com pouco texto; a fala é da autora. As frases entre
aspas são da autora (cortes marcados com […]) e nenhum número é inventado. Os números
vêm das medições do repositório (tools/medir_luzia.py) e do artigo citado no rodapé.
O texto que saiu dos slides está em va2/banca-apoio.md, como apoio à fala.

Uso:  python tools/build_banca_deck.py
Saída: outputs/banca/deck.html e outputs/banca_demonstracao.pdf
O PDF sai do Chrome (ou Edge) em modo headless.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / 'outputs' / 'banca'
HTML = OUT_DIR / 'deck.html'
PDF = ROOT / 'outputs' / 'banca_demonstracao.pdf'
TOTAL = 9

# Chrome primeiro: com o Edge já aberto, o msedge.exe headless às vezes sai antes de imprimir.
BROWSERS = [
    Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe'),
    Path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'),
    Path(r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'),
]

STAR = ('<svg viewBox="0 0 64 64" aria-hidden="true">'
        '<polygon points="32,3 25,25 3,32 25,39 32,61" fill="#b9a2f2"/>'
        '<polygon points="32,3 39,25 61,32 39,39 32,61" fill="#f08a3c"/></svg>')
# estrela "acesa pelo agente": só o contorno, luz que não é sua
STAR_DIM = ('<svg viewBox="0 0 64 64" aria-hidden="true"><polygon points="32,3 39,25 61,32 39,39 32,61 25,39 3,32 25,25" '
            'fill="none" stroke="#b9a2f2" stroke-width="3" stroke-linejoin="round"/></svg>')


def icon(path: str) -> str:
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>')


I_CODE = icon('<path d="M8 6l-6 6 6 6M16 6l6 6-6 6"/>')
I_PAPER = icon('<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6M9 13h8M9 17h6"/>')
I_DATA = icon('<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/>'
              '<path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>')
I_SHIELD = icon('<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>')
I_TERM = icon('<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9l3 3-3 3M12.5 15H17"/>')
I_PERSON = icon('<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>')
I_CHART = icon('<path d="M3 21h18M6 17v-4M11 17V9M16 17v-6"/><path d="M5 9l5-4 4 3 6-5"/>')
I_PRISM = icon('<path d="M12 3l9 17H3z"/>')
I_SPARK = icon('<path d="M12 2v6M12 16v6M2 12h6M16 12h6M5 5l3 3M16 16l3 3M19 5l-3 3M8 16l-3 3"/>')
I_SWAP = icon('<path d="M4 8h15l-4-4M20 16H5l4 4"/>')
I_EYE = icon('<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>')

# 1 in = 96 px; 1 pt = 1,333 px. A página tem 1280 × 720 px.
CSS = """
@page { size: 13.333in 7.5in; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
:root {
  --ink: #14121c; --ink2: #201d2b; --ink3: #2c2840; --paper: #f7f5fb; --white: #ffffff;
  --lil: #b9a2f2; --lil-d: #6b4fc7; --org: #f08a3c; --org-d: #c2621c;
  --txt: #f5f2fb; --txt-l: #1f1b2b; --mut: #a9a3b8; --mut-l: #5f5a6d;
}
html, body { background: var(--ink); }
body { font-family: 'Segoe UI Variable Text', 'Segoe UI', Calibri, Arial, sans-serif; color: var(--txt);
       -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.s { width: 1280px; height: 720px; padding: 54px 72px 64px; position: relative; overflow: hidden;
     background: var(--ink); page-break-after: always; break-after: page; display: flex; flex-direction: column; }
.s.light { background: var(--paper); color: var(--txt-l); }
.k { font-size: 16pt; font-weight: 600; color: var(--org); display: flex; align-items: center; gap: 10px; }
.k svg { width: 24px; height: 24px; }
.light .k { color: var(--org-d); }
h1 { font-family: 'Segoe UI Variable Display', 'Segoe UI', sans-serif; font-size: 42pt; line-height: 1.06;
     font-weight: 700; letter-spacing: -0.015em; margin-top: 12px; max-width: 1120px; }
.foot { position: absolute; left: 72px; right: 72px; bottom: 22px; font-size: 11pt; color: #8a8496;
        display: flex; justify-content: space-between; align-items: center; gap: 30px; }
.light .foot { color: #6f6a7c; }
.foot .n { font-family: Bahnschrift, 'Segoe UI', sans-serif; font-size: 12pt; white-space: nowrap; }
p, li { font-size: 18pt; line-height: 1.32; }
b { font-weight: 650; }
.mut { color: var(--mut); } .light .mut { color: var(--mut-l); }
.lil { color: var(--lil); } .org { color: var(--org); }
.light .lil { color: var(--lil-d); } .light .org { color: var(--org-d); }
.num { font-family: Bahnschrift, 'Segoe UI', sans-serif; font-weight: 600; letter-spacing: -0.01em; line-height: 1; }
code { font-family: Consolas, 'Cascadia Mono', monospace; font-size: .88em; background: var(--ink3); color: #f5d7bf;
       padding: 1px 8px; border-radius: 6px; white-space: nowrap; }
.light code { background: #ece7f6; color: #5a3fae; }

/* citação da autora: régua laranja, sem itálico para leitura a distância */
.q { border-left: 5px solid var(--org); padding: 2px 0 2px 20px; font-size: 20pt; line-height: 1.32; }
.light .q { border-left-color: var(--org-d); }
.by { font-size: 13pt; color: #8a8496; margin-top: 6px; padding-left: 25px; }
.light .by { color: #6f6a7c; }

.panel { background: var(--white); border-radius: 18px; padding: 26px 28px; box-shadow: 0 1px 0 #e6e0f1, 0 10px 30px rgba(60,40,110,.07); }
.panel.dark { background: var(--ink); color: var(--txt); box-shadow: none; }
.light .panel.dark .mut { color: var(--mut); }
.dpanel { background: var(--ink2); border-radius: 18px; padding: 26px 28px; }
.h3 { font-size: 21pt; font-weight: 700; line-height: 1.15; }
.ic { width: 56px; height: 56px; border-radius: 16px; display: grid; place-items: center; margin-bottom: 16px;
      background: #ece7f6; color: var(--lil-d); }
.ic svg { width: 30px; height: 30px; }
.ic.o { background: #ffe9d8; color: var(--org-d); }
.dark .ic, .s:not(.light) .ic { background: var(--ink3); color: var(--lil); }
.s:not(.light) .ic.o, .dark .ic.o { color: var(--org); }
.ic.star svg { width: 34px; height: 34px; }
.tag { display: inline-block; font-size: 14pt; font-weight: 650; padding: 3px 14px; border-radius: 999px; }
.band { border-radius: 16px; padding: 18px 26px; font-size: 19pt; display: flex; gap: 16px; align-items: center; }
.light .band { background: #ece7f6; color: var(--txt-l); }

/* capa */
.cover { flex-direction: row; align-items: center; padding: 0 0 0 96px;
         background: radial-gradient(circle at 78% 46%, rgba(185,162,242,.20) 0, rgba(240,138,60,.08) 22%, rgba(20,18,28,0) 46%), var(--ink); }
.cover .l { flex: 1; }
.cover .t { font-family: 'Segoe UI Variable Display', 'Segoe UI', sans-serif; font-size: 120pt; font-weight: 700;
            letter-spacing: -0.035em; line-height: .95; }
.cover .tag1 { font-size: 30pt; line-height: 1.18; margin-top: 22px; max-width: 640px; font-weight: 500; }
.cover .tag2 { font-size: 18pt; margin-top: 22px; color: var(--lil); }
.cover .star { width: 430px; height: 430px; margin-right: 90px; flex: none; position: relative; }
.cover .star svg { position: relative; filter: drop-shadow(0 0 14px rgba(240,138,60,.45)); }
.cover .halo { position: absolute; inset: -30%; border-radius: 50%; filter: blur(30px);
  background: radial-gradient(circle at 38% 50%, rgba(185,162,242,.55) 0, rgba(185,162,242,0) 50%), radial-gradient(circle at 62% 50%, rgba(240,138,60,.5) 0, rgba(240,138,60,0) 50%); }
.cover .t .lz { color: #f08a3c; text-shadow: 0 0 28px rgba(240,138,60,.75), 0 0 60px rgba(240,138,60,.4); }
.cover .t .ia { color: #fff; text-shadow: 0 0 24px rgba(255,255,255,.35); }
.cover .star svg { width: 100%; height: 100%; }
.cover .who { position: absolute; left: 96px; bottom: 44px; font-size: 16pt; color: var(--mut); }

/* problema */
.stat { display: grid; grid-template-columns: 1fr 1fr; gap: 26px; margin-top: 14px; }
.stat .num { font-size: 84pt; }
.stat .lb { font-size: 18pt; line-height: 1.25; margin-top: 10px; }
.meter { height: 14px; border-radius: 7px; background: #ece7f6; margin-top: 16px; overflow: hidden; }
.meter i { display: block; height: 100%; border-radius: 7px; }

/* como funciona */
.diag { display: grid; grid-template-columns: 330px 1fr 330px; align-items: center; margin-top: 34px; }
.chip { border-radius: 20px; padding: 26px 26px; display: grid; grid-template-columns: 62px 1fr; gap: 6px 16px; align-items: center; }
.chip svg { width: 70px; height: 70px; grid-row: span 2; }
.chip .nm { font-size: 30pt; font-weight: 700; line-height: 1; }
.chip .nm .num { font-size: 22pt; font-weight: 600; margin-left: 8px; }
.chip.a { border: 2px dashed #5a4f7c; }
.chip.a .nm .num { color: var(--lil); }
.chip.y { background: #2d2547; box-shadow: inset 0 0 0 2px var(--org), 0 0 46px rgba(240,138,60,.22); }
.chip.y .nm .num { color: var(--org); }
.state { font-size: 18pt; font-weight: 600; }
.chip.a .state { color: var(--lil); } .chip.y .state { color: var(--org); }
.conv { position: relative; text-align: center; padding: 0 22px; }
.conv .line { height: 3px; background: linear-gradient(90deg, #5a4f7c, var(--org)); position: relative; margin: 14px 0; }
.conv .line::after { content: ''; position: absolute; right: -4px; top: -8px; border: 9px solid transparent; border-left: 13px solid var(--org); }
.conv .vb { font-size: 22pt; font-weight: 700; color: var(--org); }
.conv .how { font-size: 18pt; color: #ddd8ea; line-height: 1.3; }
.under { display: grid; grid-template-columns: 330px 1fr 330px; margin-top: 8px; }
.drop { grid-column: 3; display: flex; flex-direction: column; align-items: center; }
.drop .v { width: 3px; height: 26px; background: var(--org); }
.prism { grid-column: 2 / 4; justify-self: end; display: flex; align-items: center; gap: 16px; background: var(--ink2);
         border-radius: 16px; padding: 18px 26px; }
.prism svg { width: 34px; height: 34px; color: var(--lil); }
.prism .num { font-size: 30pt; }
.legend { display: grid; grid-template-columns: 1fr 1.45fr 0.95fr; gap: 14px; border-top: 1.5px solid #2f2a40; padding-top: 16px; }
.legend div { display: flex; gap: 12px; align-items: center; font-size: 18pt; line-height: 1.25; color: #ddd8ea; }
.legend svg { width: 28px; height: 28px; flex: none; color: var(--lil); }
.legend .lm { font-family: Bahnschrift, sans-serif; font-weight: 700; font-size: 15pt; color: var(--org); width: 34px; height: 34px;
              border-radius: 50%; border: 2px solid var(--org); display: grid; place-items: center; flex: none; }


/* arquitetura */
.arch { flex: 1; display: grid; grid-template-columns: 262px 60px 1fr 60px 236px; align-items: center; padding: 18px 0 6px; }
.box { border-radius: 18px; padding: 18px 20px; background: var(--ink2); }
.box .bt { font-size: 20pt; font-weight: 700; line-height: 1.1; }
.box .bs { font-size: 15pt; color: var(--mut); margin: 2px 0 12px; }
.box.core { background: #2d2547; box-shadow: inset 0 0 0 2px var(--lil); }
.mods { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.mod { background: var(--ink); border-radius: 10px; padding: 7px 12px; font-size: 16pt; line-height: 1.2; }
.mod b { color: var(--lil); font-weight: 650; }
.cc .mod b { color: var(--org); }
.cc .mods { grid-template-columns: 1fr; }
.arr { position: relative; height: 3px; background: var(--org); margin: 0 10px 0 6px; }
.arr::after { content: ''; position: absolute; right: -6px; top: -8px; border: 9.5px solid transparent; border-left: 13px solid var(--org); }
.cyl { position: relative; background: var(--ink2); border-radius: 50% / 34px; padding: 78px 18px 26px; text-align: center;
       box-shadow: inset 0 0 0 2px #3b3552; }
.cyl::before { content: ''; position: absolute; left: 0; right: 0; top: 0; height: 68px; border-radius: 50%;
       box-shadow: inset 0 0 0 2px #3b3552; background: #2a2638; }
.cyl .bt { position: relative; }
.side { display: flex; flex-direction: column; gap: 16px; }
.loop { margin-top: 14px; border: 2px dashed var(--lil); border-radius: 14px; padding: 10px 20px; font-size: 18pt;
        display: flex; gap: 14px; align-items: center; color: #ddd8ea; }
.loop code { font-size: 17pt; }
.loop svg { width: 34px; height: 34px; flex: none; color: var(--lil); }
/* listas curtas */
ul.b { list-style: none; margin-top: 12px; }
ul.b li { position: relative; padding-left: 22px; margin: 10px 0; font-size: 18pt; line-height: 1.28; }
ul.b li::before { content: ''; position: absolute; left: 0; top: .5em; width: 9px; height: 9px; border-radius: 50%; background: var(--org); }
.term { margin-top: auto; background: var(--ink); color: var(--txt); border-radius: 16px; padding: 16px 26px;
        display: flex; align-items: center; gap: 24px; font-size: 18pt; }
.term code, .light .term code { font-size: 18pt; background: var(--ink3); color: #f5d7bf; padding: 4px 12px; }
.light .term .mut { color: var(--mut); }

/* barras de custo */
.bars .row { display: grid; grid-template-columns: 200px 1fr 120px; align-items: center; gap: 14px; margin: 10px 0; font-size: 18pt; }
.bars .tr { height: 28px; background: #ece7f6; border-radius: 6px; overflow: hidden; }
.bars .tr i { display: block; height: 100%; border-radius: 6px; }
.bars .v { font-family: Bahnschrift, sans-serif; font-size: 19pt; font-weight: 600; text-align: right; }

/* demo */
ol.task { list-style: none; counter-reset: t; }
ol.task li { counter-increment: t; display: grid; grid-template-columns: 70px 1fr; align-items: center; font-size: 22pt;
             line-height: 1.3; margin: 0 0 30px; }
ol.task li::before { content: counter(t); width: 52px; height: 52px; border-radius: 50%; display: grid; place-items: center;
             background: var(--lil); color: var(--ink); font-family: Bahnschrift, sans-serif; font-weight: 700; font-size: 18pt; }
ol.task li:nth-child(even)::before { background: var(--org); }
"""


def foot(left: str, n: int) -> str:
    return f'<div class="foot"><span>{left}</span><span class="n">{n} / {TOTAL}</span></div>'


def kick(text: str) -> str:
    return f'<div class="k">{STAR}<span>{text}</span></div>'


AUTORA = '<div class="by">Rayane France, autora</div>'

SLIDES = [
    # 1 · capa
    f"""<section class="s cover"><div class="l">
      <div class="t"><span class="lz">Luz</span><span class="ia">ia</span></div>
      <div class="tag1">a líder técnica de carreira dentro do agente de código</div>
      <div class="tag2">plugin do Claude Code · v0.6.0 · código aberto</div>
    </div>
    <div class="star"><div class="halo"></div>{STAR}</div>
    <div class="who">Rayane France · AI4Good · UFRPE 2026.2 · 09/12/2026</div>
    {foot('', 1)}
    </section>""",

    # 2 · problema
    f"""<section class="s light">
      {kick('O problema')}
      <h1>Com a IA fazendo quase tudo, quem programa entrega o que não domina</h1>
      <div style="display:grid; grid-template-columns: 0.9fr 1.1fr; gap: 44px; margin-top: 30px; align-items:center;">
        <div>
          <p class="q" style="font-size:24pt;">“[…] a presença e o acompanhamento de um líder técnico tornaram-se escassos.”</p>
          {AUTORA}
        </div>
        <div class="panel">
          <p style="font-weight:650;">Acerto ao explicar o próprio código</p>
          <div class="stat">
            <div><div class="num org">0,63</div><div class="meter"><i style="width:63%; background:var(--org-d);"></i></div>
              <div class="lb">agente edita o código</div></div>
            <div><div class="num lil">0,86</div><div class="meter"><i style="width:86%; background:var(--lil-d);"></i></div>
              <div class="lb">chatbot só dá trechos</div></div>
          </div>
        </div>
      </div>
      <div class="band" style="margin-top:auto;"><span class="ic o" style="margin:0; width:46px; height:46px;">{I_PERSON}</span>
        <span><b class="org">Quem sofre:</b> quem usa agente de código o dia todo</span></div>
      {foot('Balepur et al., 2026, <i>(Im)Paired Programming</i>, arXiv:2607.26375, Tabela 7 · 54 estudantes, GPT-4.1, p = 0,004', 2)}
    </section>""",

    # 3 · o que existe
    f"""<section class="s light">
      {kick('O que já existe')}
      <h1>O apoio de hoje ensina o código.<br>A Luzia cuida da carreira.</h1>
      <div style="display:grid; grid-template-columns: 1fr 1fr 1fr; gap: 22px; margin-top: 30px;">
        <div class="panel"><div class="ic">{I_CODE}</div>
          <div class="h3">Pear</div><p class="mut" style="font-size:16pt; margin-top:2px;">produto</p>
          <p style="margin-top:12px;">ensina o código da sessão</p></div>
        <div class="panel"><div class="ic">{I_PAPER}</div>
          <div class="h3">From Junior to Senior</div><p class="mut" style="font-size:16pt; margin-top:2px;">artigo</p>
          <p style="margin-top:12px;">mostrou o papel do sênior; não construiu um mentor</p></div>
        <div class="panel dark" style="box-shadow: inset 0 0 0 2px var(--org);"><div class="ic star">{STAR}</div>
          <div class="h3" style="color:var(--org);">Luzia</div><p class="mut" style="font-size:16pt; margin-top:2px;">proposta</p>
          <p style="margin-top:12px;">cuida da carreira, rumo à meta</p></div>
      </div>
      <div class="band" style="margin-top:auto; display:block;">
        <b>Ideia óbvia deixada de lado:</b> mais um tutor de código
        <span class="org" style="font-weight:700;">&nbsp;→&nbsp;</span> o código muda a cada tarefa; a carreira fica.
      </div>
      {foot('github.com/MitchTheStonky/pear · Feng, Yun e Wang, CHI 2026, doi:10.1145/3772318.3791642', 3)}
    </section>""",

    # 4 · como funciona
    f"""<section class="s">
      {kick('Como funciona')}
      <h1 style="font-size:38pt;">A Luzia guia até a centelha ser sua</h1>
      <div style="flex:1; display:flex; flex-direction:column; justify-content:center; padding-bottom:20px;">
      <div class="diag" style="margin-top:0;">
        <div class="chip a">{STAR_DIM}<div class="nm">.NET<span class="num">70 lm</span></div><div class="state">acesa pelo agente</div></div>
        <div class="conv">
          <div class="vb">converter</div>
          <div class="line"></div>
          <div class="how">o que você já sabe → a Luzia explica, dá dicas, faz praticar<br>você domina<br>a centelha acende</div>
        </div>
        <div class="chip y">{STAR}<div class="nm">.NET<span class="num">70 lm</span></div><div class="state">acesa por você</div></div>
      </div>
      <div class="under">
        <div class="drop"><div class="v"></div></div>
      </div>
      <div class="under" style="margin-top:0;">
        <div class="prism">{I_PRISM}<span style="font-size:20pt;">prisma · luz própria</span>
          <span class="num org">340 / 600 lm</span></div>
      </div>
      </div>
      <div class="legend">
        <div>{I_SPARK}<span><b>centelha:</b> um conceito do seu trabalho</span></div>
        <div><span class="lm">lm</span><span><b>lúmen (lm):</b> quanto vale a centelha: tipo, tempo e o quanto aproxima da meta</span></div>
        <div>{I_PRISM}<span><b>prisma:</b> uma habilidade da sua meta</span></div>
      </div>
      {foot('Luzia v0.6.0 · github.com/rayfrance/luzia', 4)}
    </section>""",

    # 5 · por dentro
    f"""<section class="s">
      {kick('Por dentro da Luzia')}
      <h1 style="font-size:38pt;">Roda na sua máquina, com o modelo da sessão</h1>
      <div class="arch">
        <div class="box cc"><div class="bt">Claude Code</div><div class="bs">sua sessão</div>
          <div class="mods"><div class="mod"><b>8</b> comandos /luzia</div><div class="mod"><b>2</b> skills</div>
            <div class="mod"><b>12</b> hooks</div><div class="mod">statusline</div></div></div>
        <div class="arr"></div>
        <div class="box core"><div class="bt">Luzia · Python local</div><div class="bs">~13,8 mil linhas</div>
          <div class="mods">
            <div class="mod"><b>contextos</b> isolados</div><div class="mod"><b>hooks</b></div>
            <div class="mod"><b>leitura</b> da sessão</div><div class="mod"><b>triagem</b></div>
            <div class="mod"><b>centelhas</b> e lm</div><div class="mod"><b>entregas</b> no git</div>
          </div></div>
        <div class="arr"></div>
        <div class="side">
          <div class="cyl"><div class="bt" style="font-size:19pt; font-weight:700;">SQLite</div>
            <div style="font-size:16pt; color:var(--mut); position:relative;">um por contexto</div></div>
          <div class="box" style="padding:14px 18px; text-align:center;"><div class="bt" style="font-size:18pt;">painel local</div>
            <div style="font-size:15pt; color:var(--mut);">localhost</div></div>
        </div>
      </div>
      <div class="loop">{I_SWAP}<span>ler e acender: <code>claude -p</code>, modelo da sessão, sem chave de API</span></div>
      {foot('Luzia v0.6.0 · github.com/rayfrance/luzia', 5)}
    </section>""",

    # 6 · método
    f"""<section class="s light">
      {kick('Como foi feito e como repetir')}
      <h1>Dados da pessoa, na máquina dela,<br>e código aberto</h1>
      <div style="display:grid; grid-template-columns: 1fr 1fr 1fr; gap: 22px; margin-top: 26px;">
        <div class="panel" style="padding:22px 26px;"><div class="ic">{I_DATA}</div><div class="h3">Dados</div>
          <ul class="b"><li>currículo, GitHub, commits</li><li>histórico do Claude Code</li><li>meta: Júnior 3 → Plena</li></ul></div>
        <div class="panel" style="padding:22px 26px;"><div class="ic o">{I_SHIELD}</div><div class="h3">Cuidado com as pessoas</div>
          <ul class="b"><li>tudo na sua máquina</li><li>contextos isolados</li><li>nada ao gestor sem prévia</li></ul></div>
        <div class="panel" style="padding:22px 26px;"><div class="ic">{I_TERM}</div><div class="h3">Como repetir</div>
          <ul class="b"><li>código aberto</li><li><b>613</b> testes + <b>5</b> e2e</li><li>medição reproduzível</li></ul></div>
      </div>
      <div class="term"><span class="mut" style="white-space:nowrap;">Instale:</span>
        <code>/plugin marketplace add rayfrance/luzia</code><code>/plugin install luzia@luzia</code></div>
      {foot('github.com/rayfrance/luzia · v0.6.0, commit 8adf3f1 · testes e2e com Playwright · tools/medir_luzia.py', 6)}
    </section>""",

    # 7 · custo
    f"""<section class="s light">
      {kick('Quanto custa')}
      <h1>Leve: roda local.<br>O tempo do modelo é o da sessão.</h1>
      <div style="display:grid; grid-template-columns: 1.55fr 1fr; gap: 24px; margin-top: 24px;">
        <div class="panel" style="padding:22px 28px;">
          <div style="display:flex; gap:56px; align-items:flex-end;">
            <div><div class="num org" style="font-size:62pt;">0,5 s</div><p class="mut" style="margin-top:6px;">por comando</p></div>
            <div><div class="num lil" style="font-size:62pt;">33 MiB</div><p class="mut" style="margin-top:6px;">pico de memória</p></div>
          </div>
          <div class="bars" style="margin-top:14px;">
            <div class="row"><span class="mut">antes, tempo</span><div class="tr"><i style="width:100%; background:#cfc6e6;"></i></div><span class="v">~13 s</span></div>
            <div class="row"><span>agora</span><div class="tr"><i style="width:3.8%; background:var(--org-d);"></i></div><span class="v org">0,5 s</span></div>
            <div class="row" style="margin-top:16px;"><span class="mut">antes, memória</span><div class="tr"><i style="width:100%; background:#cfc6e6;"></i></div><span class="v">~300 MiB</span></div>
            <div class="row"><span>agora</span><div class="tr"><i style="width:11%; background:var(--lil-d);"></i></div><span class="v lil">33 MiB</span></div>
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:18px;">
          <div class="panel dark" style="padding:24px 26px; flex:1;">
            <div class="h3 org">Por quê</div>
            <ul class="b"><li>Python local lendo um SQLite</li><li>modelo da sessão, sem chave de API</li></ul>
          </div>
          <div class="panel" style="padding:18px 22px; box-shadow: inset 0 0 0 2px var(--org-d);">
            <p><b class="org">Teste com pessoas:</b> ainda não rodou — próxima medida.</p>
          </div>
        </div>
      </div>
      {foot('medição 09/12/2026 · Luzia v0.6.0 (8adf3f1) · tools/medir_luzia.py · 3 repetições · antes = estimativa prévia da versão que chamava o modelo por API', 7)}
    </section>""",

    # 8 · visão
    f"""<section class="s">
      {kick('Visão')}
      <h1>Na empresa, a Luzia é mão dupla</h1>
      <div style="flex:1; display:grid; grid-template-columns: 1fr 90px 1fr; gap: 18px; align-items:center; padding-bottom:10px;">
        <div class="dpanel" style="padding:36px 36px;"><div class="ic">{I_PERSON}</div><div class="h3 lil">Para o colaborador</div>
          <p class="q" style="margin-top:16px; font-size:25pt; border-left-color:var(--lil);">“[…] aprender enquanto usa IA, evitando o débito técnico […]”</p></div>
        <div style="color:var(--org); display:grid; place-items:center;"><span style="width:80px; height:80px; display:block;">{I_SWAP}</span></div>
        <div class="dpanel" style="padding:36px 36px;"><div class="ic o">{I_CHART}</div><div class="h3 org">Para o gestor</div>
          <p class="q" style="margin-top:16px; font-size:25pt;">“[…] uma visão clara da evolução do projeto e dos colaboradores […]”</p></div>
      </div>
      <div style="display:flex; align-items:center; gap:18px;">
        <span class="tag" style="background:var(--ink3); color:var(--org);">Proposta, não implementada</span>
        <span class="by" style="margin:0; padding:0;">citações: Rayane France, autora</span>
      </div>
      {foot('', 8)}
    </section>""",

    # 9 · sua vez
    f"""<section class="s">
      {kick('Sua vez · 3 minutos')}
      <h1>Escolha um prisma e converta uma centelha</h1>
      <div style="flex:1; display:grid; grid-template-columns: 2fr 1fr; gap: 40px; align-items:center; padding:30px 0 10px;">
        <ol class="task">
          <li><span><code>/luzia:acender</code>: ela lista os prismas; escolha um</span></li>
          <li><span>Escolha uma das 3 centelhas: <code>/luzia:converter</code></span></li>
          <li><span>Siga a Luzia: ela guia até você dominar, e a centelha acende</span></li>
          <li><span><code>/luzia:painel</code>: veja a centelha acesa por você</span></li>
        </ol>
        <div class="dpanel" style="box-shadow: inset 0 0 0 2px var(--lil); background:#2d2547;">
          <div class="ic">{I_EYE}</div><div class="h3 lil">O que observar</div>
          <p style="margin-top:10px; font-size:21pt;">a Luzia guiando <b>você</b> até dominar</p></div>
      </div>
      {foot('se a demo travar: vídeo de reserva', 9)}
    </section>""",
]


def build_html() -> str:
    body = '\n'.join(SLIDES)
    return (f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
            f'<title>Luzia · demonstração 09/12/2026</title><style>{CSS}</style></head>'
            f'<body>{body}</body></html>')


def find_browser() -> Path | None:
    for b in BROWSERS:
        if b.exists():
            return b
    found = shutil.which('msedge') or shutil.which('chrome')
    return Path(found) if found else None


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    HTML.write_text(build_html(), encoding='utf-8')
    print(f'HTML: {HTML}')
    browser = find_browser()
    if not browser:
        print('Edge/Chrome não encontrado: abra o HTML e imprima em PDF.', file=sys.stderr)
        return 1
    # O Edge às vezes não sobrescreve um PDF aberto em outro programa, sem dar erro: imprime num
    # arquivo novo e só então troca, acusando se a troca falhar.
    tmp = PDF.with_name(PDF.stem + '.novo.pdf')
    tmp.unlink(missing_ok=True)
    import tempfile  # perfil próprio: com o navegador já aberto, o modo headless no perfil padrão não imprime
    with tempfile.TemporaryDirectory(prefix='deck-perfil-') as perfil:
        subprocess.run([str(browser), '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                        f'--user-data-dir={perfil}', f'--print-to-pdf={tmp}', HTML.as_uri()], check=True,
                       timeout=120, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not tmp.exists() or tmp.stat().st_size == 0:
        print('O navegador não gerou o PDF.', file=sys.stderr)
        return 1
    try:
        tmp.replace(PDF)
    except PermissionError:
        print(f'{PDF.name} está aberto em outro programa: feche e rode de novo. PDF novo em {tmp}', file=sys.stderr)
        return 1
    print(f'PDF:  {PDF}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
