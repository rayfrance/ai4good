"""Gera o deck da banca (demonstração da Luzia, 09/12/2026) em HTML e PDF.

Regras: o deck se lê sozinho, as frases entre aspas são da autora (copiadas sem
alteração) e nenhum número é inventado. Os números vêm das medições registradas no
repositório (tools/medir_luzia.py) e do artigo citado no rodapé de cada slide.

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
.k { font-size: 15pt; font-weight: 600; color: var(--org); display: flex; align-items: center; gap: 10px; }
.k svg { width: 22px; height: 22px; }
.light .k { color: var(--org-d); }
h1 { font-family: 'Segoe UI Variable Display', 'Segoe UI', sans-serif; font-size: 40pt; line-height: 1.06;
     font-weight: 700; letter-spacing: -0.015em; margin-top: 12px; max-width: 1100px; }
h1.m { font-size: 34pt; }
.foot { position: absolute; left: 72px; right: 72px; bottom: 22px; font-size: 11pt; color: #8a8496;
        display: flex; justify-content: space-between; align-items: center; gap: 30px; }
.light .foot { color: #6f6a7c; }
.foot .n { font-family: Bahnschrift, 'Segoe UI', sans-serif; font-size: 12pt; white-space: nowrap; }
p, li { font-size: 15pt; line-height: 1.36; }
b { font-weight: 650; }
.mut { color: var(--mut); } .light .mut { color: var(--mut-l); }
.lil { color: var(--lil); } .org { color: var(--org); }
.light .lil { color: var(--lil-d); } .light .org { color: var(--org-d); }
.num { font-family: Bahnschrift, 'Segoe UI', sans-serif; font-weight: 600; letter-spacing: -0.01em; line-height: 1; }
code { font-family: Consolas, 'Cascadia Mono', monospace; font-size: .9em; background: var(--ink3); color: #f5d7bf;
       padding: 1px 8px; border-radius: 6px; white-space: nowrap; }
.light code { background: #ece7f6; color: #5a3fae; }

/* citações da autora: régua laranja, sem itálico para leitura a distância */
.q { border-left: 4px solid var(--org); padding: 2px 0 2px 18px; font-size: 15pt; line-height: 1.38; }
.light .q { border-left-color: var(--org-d); }
.q.l { border-left-color: var(--lil); } .light .q.l { border-left-color: var(--lil-d); }
.by { font-size: 12pt; color: #8a8496; margin-top: 6px; }
.light .by { color: #6f6a7c; }

.panel { background: var(--white); border-radius: 18px; padding: 24px 26px; box-shadow: 0 1px 0 #e6e0f1, 0 10px 30px rgba(60,40,110,.07); }
.panel.dark { background: var(--ink); color: var(--txt); box-shadow: none; }
.light .panel.dark .mut { color: var(--mut); }
.tight .panel { padding: 20px 22px; }
.dpanel { background: var(--ink2); border-radius: 18px; padding: 24px 26px; }
.h3 { font-size: 17pt; font-weight: 700; margin-bottom: 8px; }
.tag { display: inline-block; font-size: 12pt; font-weight: 650; padding: 2px 12px; border-radius: 999px; vertical-align: 2px; }
.tag.ok { background: #e4f3e6; color: #24652f; } .tag.no { background: #ffe5d3; color: #8a3f08; }

/* capa */
.cover { flex-direction: row; align-items: center; padding: 0 0 0 96px;
         background: radial-gradient(circle at 78% 46%, rgba(185,162,242,.20) 0, rgba(240,138,60,.08) 22%, rgba(20,18,28,0) 46%), var(--ink); }
.cover .l { flex: 1; }
.cover .t { font-family: 'Segoe UI Variable Display', 'Segoe UI', sans-serif; font-size: 120pt; font-weight: 700;
            letter-spacing: -0.035em; line-height: .95; }
.cover .tag1 { font-size: 30pt; line-height: 1.18; margin-top: 22px; max-width: 640px; font-weight: 500; }
.cover .tag2 { font-size: 17pt; margin-top: 22px; color: var(--lil); }
.cover .star { width: 430px; height: 430px; margin-right: 90px; flex: none; }
.cover .star svg { width: 100%; height: 100%; }
.cover .who { position: absolute; left: 96px; bottom: 44px; font-size: 15pt; color: var(--mut); }
.cover .foot { left: auto; }

/* problema */
.stat { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 6px; }
.stat .num { font-size: 76pt; }
.stat .lb { font-size: 15pt; line-height: 1.3; margin-top: 8px; }
.meter { height: 12px; border-radius: 6px; background: #ece7f6; margin-top: 14px; overflow: hidden; }
.meter i { display: block; height: 100%; border-radius: 6px; }
.band { margin-top: auto; border-radius: 14px; padding: 14px 22px; font-size: 17pt; display: flex; gap: 14px; align-items: baseline; }
.light .band { background: #ece7f6; color: var(--txt-l); }

/* como funciona */
.flow { display: grid; grid-template-columns: 1fr 1.2fr 1.38fr 1.08fr 0.86fr; gap: 0; margin-top: 20px; align-items: stretch; }
.st { background: var(--ink2); border-radius: 16px; padding: 16px 16px 14px; position: relative; margin-right: 22px; display: flex; flex-direction: column; }
.st:last-child { margin-right: 0; }
.st::after { content: ''; position: absolute; right: -19px; top: 34px; border: 8px solid transparent; border-left: 11px solid var(--org); }
.st:last-child::after { display: none; }
.st.core { background: #2d2547; box-shadow: inset 0 0 0 2px var(--lil); }
.st .i { font-family: Bahnschrift, sans-serif; font-weight: 700; font-size: 15pt; width: 34px; height: 34px; border-radius: 50%;
         display: grid; place-items: center; background: var(--lil); color: var(--ink); margin-bottom: 10px; }
.st:nth-child(even) .i { background: var(--org); }
.st .h { font-size: 18pt; font-weight: 700; margin-bottom: 6px; line-height: 1.15; }
.st p { font-size: 15pt; line-height: 1.3; color: #ddd8ea; }
.st .ex { margin-top: auto; padding-top: 10px; font-size: 13pt; line-height: 1.3; color: #f5d7bf; }
.pills { display: flex; gap: 8px; margin-top: 16px; flex-wrap: wrap; }
.pill { border: 1.5px solid #3b3552; border-radius: 999px; padding: 3px 13px; white-space: nowrap; font-size: 15pt; color: #ddd8ea; }

/* barras */
.bars .row { display: grid; grid-template-columns: 150px 1fr 110px; align-items: center; gap: 14px; margin: 10px 0; font-size: 15pt; }
.bars .tr { height: 26px; background: #ece7f6; border-radius: 6px; overflow: hidden; }
.bars .tr i { display: block; height: 100%; border-radius: 6px; }
.bars .v { font-family: Bahnschrift, sans-serif; font-size: 17pt; font-weight: 600; text-align: right; }
.chips { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
.chip { background: #f3eefb; border-radius: 8px; padding: 3px 10px; font-size: 15pt; }
.chip b { font-family: Bahnschrift, sans-serif; }

/* demo */
ol.task { list-style: none; counter-reset: t; }
ol.task li { counter-increment: t; display: grid; grid-template-columns: 56px 1fr; align-items: start; font-size: 19pt;
             line-height: 1.36; margin: 0 0 26px; }
ol.task li::before { content: counter(t); width: 38px; height: 38px; border-radius: 50%; display: grid; place-items: center;
             background: var(--lil); color: var(--ink); font-family: Bahnschrift, sans-serif; font-weight: 700; font-size: 16pt; margin-top: 1px; }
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
      <div class="t">Luzia</div>
      <div class="tag1">a líder técnica de carreira dentro do agente de código</div>
      <div class="tag2">plugin do Claude Code · v0.6.0 · código aberto</div>
    </div>
    <div class="star">{STAR}</div>
    <div class="who">Rayane France · AI4Good · UFRPE 2026.2 · 09/12/2026</div>
    {foot('', 1)}
    </section>""",

    # 2 · problema
    f"""<section class="s light">
      {kick('O problema e quem sofre')}
      <h1>Com a IA fazendo a maior parte das tarefas, quem programa entrega o que não domina</h1>
      <div style="display:grid; grid-template-columns: 1fr 1.02fr; gap: 40px; margin-top: 30px;">
        <div style="display:flex; flex-direction:column; gap:18px; padding-top:6px;">
          <p class="q">“[…] com a mudança de paradigma na programação, em que a maior parte das tarefas é feita com inteligência artificial, a presença e o acompanhamento de um líder técnico tornaram-se escassos.”</p>
          <p class="q">“A oportunidade de adquirir habilidades acaba sendo mais escassa, uma vez que quem as executa são as ferramentas.”</p>
          {AUTORA}
        </div>
        <div class="panel">
          <p style="font-size:15pt; font-weight:600;">Acerto ao explicar o propósito de um trecho do próprio código</p>
          <div class="stat">
            <div><div class="num org">0,63</div><div class="meter"><i style="width:63%; background:var(--org-d);"></i></div>
              <div class="lb">com o agente que edita o código</div></div>
            <div><div class="num lil">0,86</div><div class="meter"><i style="width:86%; background:var(--lil-d);"></i></div>
              <div class="lb">com o chatbot que só dá trechos</div></div>
          </div>
          <p class="mut" style="margin-top:14px;">p = 0,004 · 54 estudantes, GPT-4.1 nas duas condições</p>
        </div>
      </div>
      <div class="band"><b class="org">Quem sofre</b><span>profissionais técnicos que trabalham o dia todo com um agente de código</span></div>
      {foot('Balepur et al., 2026, <i>(Im)Paired Programming</i>, arXiv:2607.26375, Tabela 7', 2)}
    </section>""",

    # 3 · o que existe
    f"""<section class="s light">
      {kick('O que já existe e a ideia óbvia que ficou de fora')}
      <h1 class="m">Os apoios de hoje ensinam o código da sessão.<br>A Luzia cuida da carreira.</h1>
      <div class="tight" style="display:grid; grid-template-columns: 1fr 1fr 1.08fr; gap: 20px; margin-top: 18px;">
        <div class="panel">
          <div class="h3">Pear</div>
          <p class="mut" style="font-size:15pt;">produto mais próximo</p>
          <p style="margin-top:8px;">Observa o agente no repositório e ensina nas pausas, mas ensina o código da sessão, sem plano de carreira.</p>
          <p class="q" style="margin-top:12px;">“Achei o Pear muito parecido com a minha ideia, mas ele se restringe ao código que está sendo construído.”</p>
        </div>
        <div class="panel">
          <div class="h3">From Junior to Senior</div>
          <p class="mut" style="font-size:15pt;">Feng, Yun e Wang, CHI 2026</p>
          <p style="margin-top:8px;">Mostrou que juniores oscilam entre depender demais da IA e evitá-la, e que seniores têm o olhar para guiá-los.</p>
          <p style="margin-top:10px;"><b>Mas não construiu nem testou um mentor.</b></p>
        </div>
        <div class="panel dark">
          <div class="h3" style="color:var(--org);">A Luzia</div>
          <p class="q l" style="margin-top:10px;">“A proposta é que o mentor atue como um líder técnico responsável pelo desenvolvimento do usuário”</p>
          <p style="margin-top:12px; color:#ddd8ea;">ligada à meta de carreira que a pessoa declara.</p>
        </div>
      </div>
      <div style="display:grid; grid-template-columns: 1.55fr 1fr; gap: 30px; margin-top: 14px; align-items:start;">
        <div class="band" style="margin-top:0; display:block; font-size:15pt; line-height:1.36;">
          <b>A ideia óbvia deixada de lado:</b> mais um tutor do código da sessão.
          <b>Por quê:</b> o código muda a cada tarefa; a carreira é o que fica. A Luzia mede o que é seu rumo à meta.
        </div>
        <div><p class="q">“Mas a ideia não é retroceder e ser contra a adoção do uso de IA.”</p>{AUTORA}</div>
      </div>
      {foot('github.com/MitchTheStonky/pear · Feng, Yun e Wang, CHI 2026, doi:10.1145/3772318.3791642', 3)}
    </section>""",

    # 4 · como funciona
    f"""<section class="s">
      {kick('Como funciona')}
      <h1 class="m">Do que o agente fez ao que é seu, em cinco passos</h1>
      <div class="flow">
        <div class="st"><div class="i">1</div><div class="h">Centelha</div>
          <p>um conceito que apareceu no seu trabalho com o agente; vale N&nbsp;lm</p>
          <div class="ex">.NET · vale 70 lm · acesa pelo agente</div></div>
        <div class="st"><div class="i">2</div><div class="h">Quem acendeu</div>
          <p>a Luzia lê a sessão com o modelo da própria sessão (sem chave de API) e decide se foi o agente ou você</p></div>
        <div class="st core"><div class="i">3</div><div class="h">Converter</div>
          <p>você explica o porquê; ela pergunta e avalia de 0 a 4. Com 3 ou 4 e o seu “Sim, é minha”, a centelha passa a ser <b style="color:#fff;">acesa por você</b>. “Não é minha” desfaz.</p></div>
        <div class="st"><div class="i">4</div><div class="h">Luz própria por prisma</div>
          <p>soma em lm rumo ao alvo de cada skill da meta</p>
          <div class="ex">Luz própria 340 lm · refletida 1057 lm · alvo 600 lm</div></div>
        <div class="st"><div class="i">5</div><div class="h">Dossiê</div>
          <p>evidências do que é seu, para o líder ou o PDI</p></div>
      </div>
      <div class="pills">
        <span class="pill">plugin do Claude Code</span>
        <span class="pill">modelo da sessão, sem chave de API</span>
        <span class="pill">dados na sua máquina</span>
        <span class="pill">contextos separados: emprego, freela, estudo</span>
      </div>
      <div style="margin-top:16px;">
        <p class="q l" style="color:#ddd8ea;">“Captura oportunidades de desenvolvimento de habilidade e aprimoramento da carreira, estimulando a internalização dos domínios necessários […] para que o usuário tenha propriedade intelectual do que está produzindo na sessão/projeto”</p>
      </div>
      {foot('Luzia v0.6.0 · github.com/rayfrance/luzia', 4)}
    </section>""",

    # 5 · método
    f"""<section class="s light">
      {kick('Como foi feito e como repetir')}
      <h1 class="m">Dados da própria pessoa, guardados na máquina dela, e código aberto para repetir</h1>
      <div style="display:grid; grid-template-columns: 0.9fr 1.12fr 1fr; gap: 20px; margin-top: 24px;">
        <div class="panel">
          <div class="h3 lil">De onde vêm os dados</div>
          <p>Triagem com currículo, GitHub, commits e o histórico do Claude Code só das pastas do contexto.</p>
          <p style="margin-top:10px;">A pessoa declara a meta, por exemplo <b>Júnior 3 → Plena</b>.</p>
        </div>
        <div class="panel">
          <div class="h3 org">Cuidado com as pessoas</div>
          <p>Tudo fica na máquina da pessoa. Contextos isolados (emprego, freela, estudo); um hook bloqueia ler pastas de outro contexto. Nada vai ao gestor sem prévia. “Não é minha” desfaz qualquer luz automática. Nomes de empresa nunca vão para o repositório.</p>
          <p class="mut" style="margin-top:8px;">Sem pessoas no teste ainda (slide 7).</p>
        </div>
        <div class="panel dark">
          <div class="h3 lil">Como repetir</div>
          <p>Instalar em 2 linhas:</p>
          <p style="margin-top:6px; font-size:14pt; line-height:1.7;"><code>/plugin marketplace add rayfrance/luzia</code><br><code>/plugin install luzia@luzia</code></p>
          <p style="margin-top:8px;"><b class="num" style="font-size:20pt; color:var(--org);">613</b> testes automatizados + <b class="num" style="font-size:20pt; color:var(--org);">5</b> de ponta a ponta no navegador (Playwright)</p>
          <p style="margin-top:6px;">Medição: <code>tools/medir_luzia.py</code></p>
        </div>
      </div>
      <div style="margin-top:auto;"><p class="q">“porém a metodologia aplicada nessa prática ainda precisa ser refinada”</p>{AUTORA}</div>
      {foot('código aberto: github.com/rayfrance/luzia · v0.6.0, commit 8adf3f1', 5)}
    </section>""",

    # 6 · custo
    f"""<section class="s light">
      {kick('Quanto custa')}
      <h1 class="m">Leve: a Luzia roda local.<br>O tempo do modelo é o da sessão.</h1>
      <div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 24px; margin-top: 24px;">
        <div class="panel" style="padding:20px 26px;">
          <div style="display:flex; gap:44px; align-items:flex-end;">
            <div><div class="num org" style="font-size:58pt;">0,5 s</div><p class="mut">por comando, em média</p></div>
            <div><div class="num lil" style="font-size:58pt;">33 MiB</div><p class="mut">pico de memória por comando</p></div>
          </div>
          <div class="bars" style="margin-top:12px;">
            <p style="font-weight:650;">Tempo por execução</p>
            <div class="row"><span class="mut">linha de base</span><div class="tr"><i style="width:100%; background:#cfc6e6;"></i></div><span class="v">~13 s</span></div>
            <div class="row"><span>medido</span><div class="tr"><i style="width:3.8%; background:var(--org-d);"></i></div><span class="v org">0,5 s</span></div>
            <p style="font-weight:650; margin-top:10px;">Pico de memória</p>
            <div class="row"><span class="mut">linha de base</span><div class="tr"><i style="width:100%; background:#cfc6e6;"></i></div><span class="v">~300 MiB</span></div>
            <div class="row"><span>medido</span><div class="tr"><i style="width:11%; background:var(--lil-d);"></i></div><span class="v lil">33 MiB</span></div>
          </div>
          <div class="chips">
            <span class="chip">hoje <b>0,56</b></span><span class="chip">centelhas <b>0,42</b></span><span class="chip">converter <b>0,53</b></span>
            <span class="chip">registrar <b>0,50</b></span><span class="chip">confirmar <b>0,57</b></span><span class="chip">tarefa inteira <b>≈ 2,6 s</b></span>
          </div>
        </div>
        <div class="panel dark" style="padding:22px 24px;">
          <div class="h3 org">Por quê</div>
          <p style="color:#ddd8ea;">Na 0.6 os comandos não chamam modelo: são Python local lendo um SQLite.</p>
          <p style="color:#ddd8ea; margin-top:10px;">O que chama modelo (acender centelhas, ler a sessão) usa o modelo da própria sessão do Claude Code, sem chave de API; esse tempo é o do modelo.</p>
          <p style="color:#ddd8ea; margin-top:10px;">Na versão anterior, uma triagem completa levou <b style="color:#fff;">150,7 s</b>, dos quais <b style="color:#fff;">141,0 s</b> eram do modelo (média de 3, 07/12/2026, v0.5.1).</p>
          <p class="mut" style="margin-top:10px;">Linha de base: estimativa feita antes de medir, para a versão que chamava o modelo por API.</p>
        </div>
      </div>
      {foot('medição 09/12/2026 · Luzia v0.6.0 (8adf3f1) · tools/medir_luzia.py · 3 repetições · Windows 11, 12 CPUs, 15,7 GiB RAM', 6)}
    </section>""",

    # 7 · o que mostra e o que não mostra
    f"""<section class="s light">
      {kick('O que o resultado mostra e o que não mostra')}
      <div style="display:grid; grid-template-columns: 1fr 1.05fr; gap: 34px; margin-top: 16px;">
        <div>
          <div style="font-family:'Segoe UI Variable Display','Segoe UI',sans-serif; font-size:31pt; font-weight:700; line-height:1.1; letter-spacing:-0.01em;">Ainda não dá para afirmar que a Luzia melhora a compreensão do código.</div>
          <p style="margin-top:16px;">O teste com pessoas não rodou: Luzia × um agente que explica o código, mesmo modelo, 8 min, 4 perguntas + uma extensão sem IA, 0 a 10 pontos, correção às cegas. <b>É a próxima medida.</b></p>
        </div>
        <div class="panel" style="padding:20px 24px;">
          <div class="h3" style="font-size:16pt;">Piloto técnico de ablação, sem pessoas</div>
          <p class="mut" style="margin-top:-4px;">9 triagens, 07/12/2026, versão anterior 0.5.1 · hipóteses fixadas antes de rodar</p>
          <p style="margin-top:12px;"><span class="tag ok">passou</span> <b>Sem o currículo:</b> nenhum nível mudou.</p>
          <p style="margin-top:10px;"><span class="tag no">não passou</span> <b>Sem o histórico das IAs:</b> os níveis caíram 0,43 ponto, abaixo do limiar de 0,5. A memória viva pesa menos do que a regra promete.</p>
        </div>
      </div>
      <div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 30px; margin-top: 30px; align-items:end;">
        <div>
          <div class="h3 org" style="font-size:16pt;">A falha que eu já vi</div>
          <p class="q">“Com o histórico entre IAs, a Luzia sugeriu DDD 1/5 só porque a minha nota do capítulo 1 estava parada no vault do obsidian que eu pedi para entrar na triagem.” “O certo seria partir da minha autoavaliação, e quem sofre sou eu, com um mapa e um plano de estudo errados.”</p>
          {AUTORA}
        </div>
        <div class="panel dark" style="padding:18px 22px;">
          <div class="h3 lil" style="font-size:16pt;">O que mudou na 0.6 por causa disso</div>
          <p style="color:#ddd8ea;">A luz própria não vem mais de palavra citada: a Luzia lê a sessão e a pessoa confirma (“Sim, é minha”) ou desfaz (“Não é minha”).</p>
        </div>
      </div>
      {foot('piloto técnico: 9 triagens, 07/12/2026, Luzia v0.5.1', 7)}
    </section>""",

    # 8 · visão
    f"""<section class="s">
      {kick('Visão')}
      <h1>Na empresa, a Luzia é mão dupla</h1>
      <div style="display:grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-top: 30px;">
        <div class="dpanel"><div class="h3 lil">Para o colaborador</div>
          <p class="q l" style="font-size:17pt;">“A Luzia pode ajudar o colaborador a aprender enquanto usa IA, evitando o débito técnico que surge com o uso massivo dessa tecnologia.”</p></div>
        <div class="dpanel"><div class="h3 org">Para o gestor</div>
          <p class="q" style="font-size:17pt;">“Também oferece ao gestor uma visão clara da evolução do projeto e dos colaboradores, permitindo avaliar se o investimento em produtividade está realmente gerando resultados.”</p></div>
      </div>
      <div style="margin-top:28px; max-width:1000px;">
        <p class="q" style="font-size:19pt; border-left-width:5px;">“é estimular o uso de forma funcional e produtiva, de forma que as pessoas usem verdadeiramente ao seu favor e sem a falsa ilusão de poder que a IA traz.”</p>
        {AUTORA}
      </div>
      <p class="mut" style="margin-top:auto;">Proposta, não implementada nem testada. A pessoa escolhe o que leva ao gestor, pelo dossiê.</p>
      {foot('', 8)}
    </section>""",

    # 9 · sua vez
    f"""<section class="s">
      {kick('Sua vez · 3 minutos')}
      <h1>Escolha um prisma e converta uma centelha</h1>
      <div style="display:grid; grid-template-columns: 1.55fr 1fr; gap: 34px; margin-top: 28px; align-items:start;">
        <ol class="task">
          <li><span>No meu Claude Code, digite <code>/luzia:acender</code> e um prisma que <b>você</b> escolher (SQL, C#, JavaScript, Testes e Qualidade…).</span></li>
          <li><span>A Luzia acende 3 centelhas. Escolha uma e digite <code>/luzia:converter</code> com o título dela (ou um pedaço).</span></li>
          <li><span>Responda com as suas palavras. Ela pergunta e avalia de 0 a 4; com o seu “Sim, é minha”, a centelha passa a ser acesa por você.</span></li>
          <li><span>Abra <code>/luzia:painel</code> e veja a centelha acesa por você e a luz própria do prisma.</span></li>
        </ol>
        <div style="display:flex; flex-direction:column; gap:16px;">
          <div class="dpanel" style="box-shadow: inset 0 0 0 2px var(--lil); background:#2d2547;"><div class="h3 lil">O que observar</div>
            <p style="font-size:17pt;">A técnica central avaliando a <b>sua</b> resposta, sobre o prisma que <b>você</b> escolheu.</p></div>
          <div class="dpanel"><div class="h3 org">Por que no meu notebook</div>
            <p style="color:#ddd8ea; font-size:17pt;">A Luzia é um plugin que vive no Claude Code de quem a usa e parte da triagem da pessoa; por isso você usa o meu, num perfil de demonstração.</p></div>
        </div>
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
