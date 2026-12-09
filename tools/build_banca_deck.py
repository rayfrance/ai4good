"""Gera o deck da banca (seminário · demonstração, 09/12) em HTML e PDF.

Regras do guia (lucassf.pages.dev/ai4good/artefatos/5-demonstracao): o deck se lê
sozinho, a fala e as frases são da autora, e nenhum número é inventado. As frases
entre aspas vêm de textos já escritos pela Rayane; a origem de cada uma está em
va2/banca.md. Os números vêm de va2/sem2.md, va2/sem3.md e va2/exp.md.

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

# Chrome primeiro: com o Edge já aberto, o msedge.exe headless às vezes sai antes de imprimir.
BROWSERS = [
    Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe'),
    Path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'),
    Path(r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'),
]

STAR = ('<svg viewBox="0 0 64 64" aria-hidden="true">'
        '<polygon points="32,3 25,25 3,32 25,39 32,61" fill="#b9a2f2"/>'
        '<polygon points="32,3 39,25 61,32 39,39 32,61" fill="#f08a3c"/></svg>')

CSS = """
@page { size: 13.333in 7.5in; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: #14121c; }
body { font-family: 'Segoe UI', Calibri, Arial, sans-serif; color: #f5f2fb; }
.s { width: 13.333in; height: 7.5in; padding: 0.6in 0.75in 0.5in; position: relative;
     page-break-after: always; break-after: page; overflow: hidden; background: #14121c; }
.s.light { background: #f7f5fb; color: #1f1b2b; }
.k { font-size: 15pt; letter-spacing: .14em; text-transform: uppercase; color: #f08a3c; font-weight: 600; }
.light .k { color: #c2621c; }
h1 { font-size: 38pt; line-height: 1.12; font-weight: 700; margin-top: .14in; max-width: 11.6in; }
h1 em { font-style: normal; color: #b9a2f2; }
.light h1 em { color: #6b4fc7; }
.foot { position: absolute; left: .75in; right: .75in; bottom: .28in; font-size: 10.5pt; color: #8a8496;
        display: flex; justify-content: space-between; gap: .4in; }
.light .foot { color: #6f6a7c; }
.grid { display: grid; gap: .3in; margin-top: .45in; }
.card { background: #201d2b; border-radius: 14px; padding: .3in .32in; }
.light .card { background: #ffffff; box-shadow: 0 2px 10px rgba(40,30,70,.10); }
.card h3 { font-size: 17pt; margin-bottom: .1in; }
.card p, .card li { font-size: 15pt; line-height: 1.38; }
.muted { color: #a9a3b8; }
.light .muted { color: #5f5a6d; }
.q { font-size: 15pt; line-height: 1.4; font-style: italic; }
.src { font-size: 11pt; color: #8a8496; margin-top: .12in; font-style: normal; }
.light .src { color: #6f6a7c; }
.big { font-size: 60pt; font-weight: 700; line-height: 1; }
.lil { color: #b9a2f2; } .org { color: #f08a3c; }
.light .lil { color: #6b4fc7; } .light .org { color: #c2621c; }
.cover { display: flex; align-items: center; gap: .7in; height: 100%; }
.cover svg { width: 3.6in; height: 3.6in; flex: none; }
.cover .t { font-size: 80pt; font-weight: 700; line-height: 1; }
.cover .sub { font-size: 24pt; margin-top: .25in; color: #b9a2f2; }
.cover .sub2 { font-size: 24pt; margin-top: .08in; color: #f08a3c; }
.cover .who { font-size: 14pt; margin-top: .6in; color: #a9a3b8; }
.flow { display: grid; grid-template-columns: repeat(4, 1fr); gap: .22in; margin-top: .5in; }
.step { background: #201d2b; border-radius: 14px; padding: .28in .26in; position: relative; }
.step .n { width: .5in; height: .5in; border-radius: 50%; display: grid; place-items: center;
           font-weight: 700; font-size: 16pt; color: #14121c; background: #b9a2f2; margin-bottom: .16in; }
.step:nth-child(even) .n { background: #f08a3c; }
.step h3 { font-size: 18pt; margin-bottom: .08in; }
.step p { font-size: 14pt; line-height: 1.35; color: #d9d4e6; }
.strip { margin-top: .35in; display: flex; gap: .22in; }
.pill { background: #2a2638; border-radius: 999px; padding: .1in .26in; font-size: 14pt; }
.bars { margin-top: .2in; }
.bar { display: grid; grid-template-columns: 1.7in 1fr 1.5in; align-items: center; gap: .2in; margin: .14in 0; font-size: 14pt; }
.track { height: .34in; background: #ebe7f3; border-radius: 6px; overflow: hidden; }
.fill { height: 100%; border-radius: 6px; }
.tag { display: inline-block; font-size: 12pt; font-weight: 600; padding: .04in .14in; border-radius: 999px;
       background: #ffe7d4; color: #8a3f08; }
.no { font-size: 46pt; font-weight: 700; line-height: 1.05; color: #c2621c; }
ol.task { margin-top: .35in; padding-left: 0; list-style: none; counter-reset: t; }
ol.task li { counter-increment: t; display: grid; grid-template-columns: .6in 1fr; align-items: start;
             font-size: 17pt; line-height: 1.35; margin: .2in 0; }
ol.task li::before { content: counter(t); width: .48in; height: .48in; border-radius: 50%; display: grid;
             place-items: center; background: #b9a2f2; color: #14121c; font-weight: 700; font-size: 16pt; }
code { font-family: Consolas, 'Courier New', monospace; background: #2a2638; color: #f5d7bf;
       padding: .01in .1in; border-radius: 6px; font-size: .92em; white-space: nowrap; }
"""


def foot(left: str, n: int) -> str:
    return f'<div class="foot"><span>{left}</span><span>{n} / 8</span></div>'


SLIDES = [
    # 1 · capa
    f"""<section class="s"><div class="cover">{STAR}<div>
      <div class="t">Luzia</div>
      <div class="sub">a líder técnica de carreira dentro do agente</div>
      <div class="sub2">da luz refletida à luz própria</div>
      <div class="who">Rayane France · Tópicos Avançados em IA · AI4Good · UFRPE 2026.2 · banca de 09/12/2026</div>
    </div></div></section>""",

    # 2 · problema
    f"""<section class="s light">
      <div class="k">o problema e quem sofre</div>
      <h1>Com a IA fazendo a maior parte das tarefas, <em>quem programa entrega o que não domina</em></h1>
      <div class="grid" style="grid-template-columns: 1.15fr 1fr;">
        <div class="card">
          <p class="q">“[…] com a mudança de paradigma na programação, em que a maior parte das tarefas é feita com inteligência artificial, a presença e o acompanhamento de um líder técnico tornaram-se escassos.”</p>
          <p class="src">Rayane, rascunho do sem1</p>
        </div>
        <div class="card">
          <div style="display:flex; gap:.35in; align-items:flex-end;">
            <div><div class="big org">0,63</div><div class="muted" style="font-size:13pt;">com o agente que edita o código</div></div>
            <div><div class="big lil">0,86</div><div class="muted" style="font-size:13pt;">com o chatbot que só dá trechos</div></div>
          </div>
          <p style="font-size:14pt; margin-top:.2in;">acerto ao explicar o propósito de um trecho <b>do próprio código</b> (p = 0,004)</p>
          <p class="src">54 estudantes, GPT-4.1 nas duas condições. Balepur et al., 2026, <i>(Im)Paired Programming</i>, preprint arXiv:2607.26375, Tabela 7</p>
        </div>
      </div>
      {foot('quem sofre: profissionais técnicos que trabalham o dia todo com um agente de código', 2)}
    </section>""",

    # 3 · o que existe e a contribuição
    f"""<section class="s light">
      <div class="k">o que já existe e o que a Luzia acrescenta</div>
      <h1>O apoio de hoje olha para o código. <em>A Luzia olha para a carreira.</em></h1>
      <div class="grid" style="grid-template-columns: 1fr 1fr 1.1fr;">
        <div class="card"><h3>Pear · produto mais próximo</h3>
          <p class="q">“Achei o Pear muito parecido com a minha ideia, mas ele se restringe ao código que está sendo construído.”</p>
          <p class="src">Rayane, sem1 · github.com/MitchTheStonky/pear</p></div>
        <div class="card"><h3>From Junior to Senior · artigo mais próximo</h3>
          <p class="q">“[…] relata exatamente o papel importante de um sênior na carreira de um júnior […]”</p>
          <p class="src">Rayane, sem1 · Feng, Yun e Wang, CHI 2026, doi:10.1145/3772318.3791642</p></div>
        <div class="card" style="background:#1f1b2b; color:#f5f2fb;"><h3 class="org">A Luzia</h3>
          <p class="q">“A proposta é que o mentor atue como um líder técnico responsável pelo desenvolvimento do usuário”, ligado à meta de carreira que a pessoa declara.</p>
          <p class="src" style="color:#a9a3b8;">o óbvio deixado de lado: um apoio focado só no código</p></div>
      </div>
      {foot('seleção do cmp.md § 4 e decisões do sem1 (04/11/2026)', 3)}
    </section>""",

    # 4 · como funciona
    f"""<section class="s">
      <div class="k">como funciona</div>
      <h1>Enquanto o agente trabalha, <em>a Luzia transforma o que ele fez em aprendizado seu</em></h1>
      <div class="flow">
        <div class="step"><div class="n">1</div><h3>Centelha</h3><p>um conceito que apareceu no seu trabalho com o agente</p></div>
        <div class="step"><div class="n">2</div><h3>Conversão</h3><p>você explica, decide e defende, no tempo de espera de uma tarefa longa</p></div>
        <div class="step"><div class="n">3</div><h3>Luz própria</h3><p>o quanto de cada prisma (skill) da sua meta você já domina</p></div>
        <div class="step"><div class="n">4</div><h3>Dossiê</h3><p>evidências do que é seu, para levar ao líder ou ao PDI</p></div>
      </div>
      <div class="strip">
        <span class="pill">plugin do Claude Code · comandos <code>/luzia:*</code></span>
        <span class="pill">usa o modelo da sessão, sem chave de API</span>
        <span class="pill">dados na sua máquina</span>
      </div>
      {foot('Luzia v0.6.0 · github.com/rayfrance/luzia', 4)}
    </section>""",

    # 5 · custo
    f"""<section class="s light">
      <div class="k">quanto custa, medido na v0.5.1</div>
      <h1>Leve na memória. <em>O tempo é o do modelo da sessão.</em></h1>
      <div class="grid" style="grid-template-columns: 1.5fr 1fr; margin-top:.35in;">
        <div class="card">
          <h3>tempo total de uma triagem</h3>
          <div class="bars">
            <div class="bar"><span>estimado (flx)</span><div class="track"><div class="fill" style="width:8.6%; background:#cfc6e6;"></div></div><b>~13 s</b></div>
            <div class="bar"><span>medido</span><div class="track" style="display:flex;"><div class="fill" style="width:6.5%; background:#c2621c; border-radius:6px 0 0 6px;"></div><div class="fill" style="width:93.5%; background:#6b4fc7; border-radius:0 6px 6px 0;"></div></div><b>150,7 s</b></div>
          </div>
          <p style="font-size:12.5pt; margin:.04in 0 0 1.9in;"><span class="org">■</span> Luzia 9,7 s &nbsp; <span class="lil">■</span> modelo 141,0 s</p>
          <h3 style="margin-top:.25in;">pico de memória</h3>
          <div class="bars">
            <div class="bar"><span>estimado (flx)</span><div class="track"><div class="fill" style="width:100%; background:#f3d2b8;"></div></div><b>~300 MiB</b></div>
            <div class="bar"><span>medido</span><div class="track"><div class="fill" style="width:19.2%; background:#c2621c;"></div></div><b>57,5 MiB</b></div>
          </div>
        </div>
        <div class="card">
          <h3>por que</h3>
          <p style="font-size:14.5pt; line-height:1.4;">Na v0.5.1 a Luzia não chama o modelo: ela prepara o pedido, e o agente da sessão (aqui, Claude Opus 5.5 num subagente) responde. Sem chave de API, mas a triagem espera o modelo.</p>
          <p style="font-size:14.5pt; line-height:1.4; margin-top:.18in;">Variou de 93 a 208 s: a triagem faz 1 ou 2 pedidos ao modelo.</p>
        </div>
      </div>
      {foot('média de 3 triagens em 07/12/2026 · Luzia v0.5.1 (7f8e0fd) · notebook Windows 11, 12 CPUs, 16 GiB · tools/medir_luzia.py', 5)}
    </section>""",

    # 6 · resultado
    f"""<section class="s light">
      <div class="k">o resultado do teste e o que ele não mostra</div>
      <div class="grid" style="grid-template-columns: 1fr 1fr; margin-top:.3in;">
        <div>
          <div class="no">O teste de 25/11 não rodou.</div>
          <p style="font-size:16pt; line-height:1.4; margin-top:.3in;">O planejado: Luzia × um agente que explica o código, mesmo modelo, 8 min de conversa, depois 4 perguntas e uma extensão sem IA (0 a 10 pontos), com correção às cegas.</p>
          <p style="font-size:16pt; line-height:1.4; margin-top:.2in;"><b>Por isso, não dá para afirmar</b> que a Luzia melhora a compreensão do código nem a evolução na carreira. É a próxima medida.</p>
        </div>
        <div class="card">
          <h3>a falha que eu já vi</h3>
          <p class="q">“[…] a Luzia sugeriu DDD 1/5 só porque a minha nota do capítulo 1 estava parada no vault do obsidian […]. O certo seria partir da minha autoavaliação, e quem sofre sou eu, com um mapa e um plano de estudo errados.”</p>
          <p class="src">Rayane, sem2 (versão de 11/11)</p>
          <h3 style="margin-top:.25in;">na v0.5.1, piloto de 07/12 (9 triagens, sem pessoas)</h3>
          <p style="font-size:15pt; line-height:1.38;"><b>Sem o currículo:</b> nenhum nível mudou (passou). <b>Sem o histórico das IAs:</b> os níveis caíram 0,43 ponto, abaixo do limiar de 0,5 (caiu): a memória viva pesa menos do que a regra promete. Não há gabarito: a autoavaliação não está gravada.</p>
          <p class="src">va2/exp.md § 5 · tools/piloto_exp.py · hipóteses fixadas antes de rodar</p>
        </div>
      </div>
      {foot('teste com pessoas: va2/sem3-kit.md, tabela outputs/sem3/tabela.csv vazia · piloto técnico: outputs/exp/piloto.csv', 6)}
    </section>""",

    # 7 · visão de futuro
    f"""<section class="s">
      <div class="k">visão de futuro</div>
      <h1>Na empresa, a Luzia é <em>mão dupla</em></h1>
      <div class="grid" style="grid-template-columns: 1fr 1fr;">
        <div class="card"><h3 class="lil">para o colaborador</h3>
          <p class="q">“A Luzia pode ajudar o colaborador a aprender enquanto usa IA, evitando o débito técnico que surge com o uso massivo dessa tecnologia.”</p></div>
        <div class="card"><h3 class="org">para o gestor</h3>
          <p class="q">“Também oferece ao gestor uma visão clara da evolução do projeto e dos colaboradores, permitindo avaliar se o investimento em produtividade está realmente gerando resultados.”</p></div>
      </div>
      <p class="muted" style="font-size:14pt; margin-top:.35in;">Proposta, não implementada nem testada. A avaliação é qualitativa, e a pessoa escolhe o que leva ao gestor no dossiê.</p>
      {foot('Rayane, 07/12/2026', 7)}
    </section>""",

    # 8 · sua vez
    f"""<section class="s">
      <div class="k">sua vez · cerca de 3 minutos, no meu notebook</div>
      <h1>Escolha um prisma <em>e converta uma centelha</em></h1>
      <div class="grid" style="grid-template-columns: 1.45fr 1fr; margin-top:.2in; align-items:start;">
        <ol class="task" style="margin-top:0;">
          <li><span>No meu Claude Code, digite <code>/luzia:acender</code> e um prisma que você escolher: SQL, C#, JavaScript, Testes e Qualidade…</span></li>
          <li><span>A Luzia acende 3 centelhas. Escolha uma e digite <code>/luzia:converter</code> com o título dela (ou um pedaço).</span></li>
          <li><span>Responda com as suas palavras. Ela pergunta e avalia; com o seu <b>Sim, é minha</b>, a centelha passa a ser acesa por você.</span></li>
          <li><span>Abra <code>/luzia:painel</code> e veja a centelha acesa por você e a luz própria do prisma.</span></li>
        </ol>
        <div class="card"><h3 class="org">por que no meu notebook</h3>
          <p style="font-size:14.5pt; line-height:1.4;">A Luzia não é um app para instalar: é um plugin que vive dentro do Claude Code de quem a usa. Ela usa o modelo dessa sessão e parte de uma triagem feita com os dados da pessoa (currículo, GitHub, commits).</p>
          <p style="font-size:14.5pt; line-height:1.4; margin-top:.15in;">Por isso você usa o meu Claude Code, no meu perfil, com a triagem já feita.</p>
        </div>
      </div>
      {foot('se a demo travar: vídeo de reserva no slot demo do painel', 8)}
    </section>""",
]


def build_html() -> str:
    body = '\n'.join(SLIDES)
    return (f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
            f'<title>Luzia · banca 09/12</title><style>{CSS}</style></head>'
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
