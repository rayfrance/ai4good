# banca · Rayane Thaís Gomes de Lima France

> roteiro do [seminário · demonstração](https://lucassf.pages.dev/ai4good/artefatos/5-demonstracao): 10 min por visita, cerca de 4 de fala, 3 em que a banca usa a demo e 3 de perguntas. Entrega no slot `demo` do painel: o link do deck em PDF e o do vídeo de reserva.

**deck:** [`outputs/banca_demonstracao.pdf`](../outputs/banca_demonstracao.pdf), 9 slides, gerado por `python tools/build_banca_deck.py` (HTML em `outputs/banca/deck.html`, PDF pelo Chrome em modo headless). Para mudar uma frase, edite o script e rode de novo.

**link do deck para o painel:** https://github.com/rayfrance/ai4good/blob/feature/va2-sem3/outputs/banca_demonstracao.pdf (push de 09/12/2026, commit `dd8b8e9`; abre sem login)

**vídeo de reserva:** [preencha: link do vídeo de 1 a 2 min]

**a versão da demo:** Luzia v0.6.0 (publicada em 09/12, commit `8adf3f1`), [github.com/rayfrance/luzia](https://github.com/rayfrance/luzia), no Claude Code do meu notebook, com o modelo da sessão. Reserva: a v0.5.1 (`7f8e0fd`).

> [!note] Montagem assistida por IA (Claude Code, 07/12/2026), a pedido da autora
> As frases entre aspas nos slides são trechos de textos que a Rayane já escreveu, sem a origem no slide (a banca não conhece as atividades); a origem está no roteiro abaixo; cortes estão marcados com […]. Títulos, rótulos e a tarefa do slide 9 são da IA: troque o que não soar como você. A fala é da autora e fica em branco. Nenhum número foi criado aqui: todos vêm das folhas citadas.

## slides, de onde vem cada coisa

| slide | o que aparece | origem do texto e dos números |
|:--|:--|:--|
| 1 · capa | Luzia, “a líder técnica de carreira dentro do agente”, “da luz refletida à luz própria” | subtítulo do sem2 (capa); tese do README da Luzia |
| 2 · problema | citação do problema + 0,63 × 0,86 | citação: `sem1.md`, rascunho da frase 1. Números: `sem3.md`, slide 1 (Balepur et al., 2026, preprint, Tabela 7) |
| 3 · o que existe | Pear, From Junior to Senior, a Luzia | citações: `sem1.md`, frases 1, 2 e 3. “Apoio focado só no código”: pergunta científica do sem1 (ROADMAP) |
| 4 · como funciona | centelha acesa pelo agente → converter → acesa por você → luz própria do prisma; legenda de centelha, lúmen e prisma | README da Luzia v0.6.0 e descrições dos comandos `/luzia:*` |
| 5 · por dentro | arquitetura: Claude Code (8 comandos, 2 skills, 12 hooks, statusline) → Luzia em Python local (contextos, hooks, leitura da sessão, triagem, jogo, entregas) → SQLite por contexto e painel local; `claude -p` com o modelo da sessão | código da Luzia v0.6.0; detalhes em `banca-apoio.md`, "Detalhamento técnico" |
| 7 · custo | 0,5 s e 33 MiB por comando na v0.6.0 × ~13 s e ~300 MiB estimados antes; "teste com pessoas: ainda não rodou" | medição de 09/12/2026, 3 repetições da tarefa da banca numa cópia do perfil |
| fora do deck · resultado | o teste com pessoas não rodou; o piloto de ablação e a falha do DDD ficam em `banca-apoio.md`, para as perguntas | decisão da autora em 09/12 |
| 8 · visão de futuro | mão dupla: colaborador e gestor | texto da autora de 07/12/2026 |
| 9 · sua vez | tarefa para a banca fazer sozinha | sugestão da IA, **testada em 07/12** na v0.5.1 numa cópia do perfil da banca (seção abaixo). `/luzia:acender` só aceita prismas da trajetória; os exemplos são os prismas atuais. Card “por que no meu notebook”: ideia da autora em 07/12 (a Luzia é plugin do Claude Code, não app instalável), redação da IA |

## custo medido na v0.5.1 · 07/12/2026

- **O que foi medido:** 3 triagens completas da Luzia v0.5.1 (`7f8e0fd`, repositório [rayfrance/luzia](https://github.com/rayfrance/luzia)), no modo agente, sobre uma **cópia** dos dados reais da autora (a pasta original não foi tocada; a cópia foi apagada depois). Notebook Windows 11, 12 CPUs, 16 GiB.
- **Como:** `tools/medir_luzia.py` mede o tempo de parede e o pico de memória (`peak_wset`) de cada comando da Luzia. O passo do modelo foi feito como no uso normal: um subagente do Claude Code (Claude Opus 5.5) leu o pedido e gravou a resposta; o tempo vai do pedido gravado à resposta gravada. Registro linha a linha em [`outputs/banca/medicao-luzia.jsonl`](../outputs/banca/medicao-luzia.jsonl), só com números.

| execução | Luzia (local) | modelo da sessão | pedidos ao modelo | total | pico de memória |
|:--|--:|--:|:--:|--:|--:|
| 1 | 11,96 s | 195,63 s | 2 | 207,59 s | 57,5 MiB |
| 2 | 6,51 s | 86,90 s | 1 | 93,41 s | 57,5 MiB |
| 3 | 10,72 s | 140,46 s | 2 | 151,18 s | 57,4 MiB |
| **média** | **9,73 s** | **140,99 s** | | **150,73 s** | **57,5 MiB** |

- **Contra o flx (~13 s e ~300 MiB):** a memória ficou cerca de 5× menor; o tempo ficou cerca de 11× maior, quase todo no modelo da sessão. A Luzia sozinha leva menos de 10 s.
- **Limites:** o tempo do modelo inclui a sobrecarga do subagente e depende do modelo e da carga do serviço; a 1ª execução da tabela teve o preparo medido pelo rascunho do mesmo método. A triagem não é o que a banca faz (acender e converter), que não foi medido.
- **Comparação com o sem2:** na versão `9727f6e`, com Gemini flash-lite por chave de API, a triagem levou 13,14 s e 76,7 MiB (`sem2.md`). A troca para o modelo da sessão tirou a chave de API e trocou tempo por isso.

## a fala, sem IA (cerca de 4 min)

> Roteiro montado só com frases suas, na ordem do deck novo (9 slides). Onde está [sua fala], a frase é sua de escrever.

- **slide 1 · Capa**
  - [sua fala: apresentação, 1 frase]
- **slide 2 · O problema e quem sofre**
  - "a presença e o acompanhamento de um líder técnico tornaram‑se escassos." <!-- sem1.md:17 -->
  - "antes, esse era o papel de um líder técnico do lado." <!-- sem1.md:39 -->
  - "A oportunidade de adquirir habilidades acaba sendo mais escassa, uma vez que quem as executa são as ferramentas." <!-- cmp.md:209 -->
  - "você acaba por apenas orquestrá-las, sem de fato ter propriedade intelectual sobre o que é produzido." <!-- cmp.md:209 -->
- **slide 3 · O que já existe**
  - "a diferença para o Pear não é ensinar mais código: é a abordagem." <!-- sem1.md:54 -->
  - "Mas a ideia não é retroceder e ser contra a adoção do uso de IA." <!-- cmp.md:209 -->
- **slide 4 · Como funciona**
  - "ele é um plugin do agente: enquanto eu trabalho, ele acompanha cada tarefa e atualiza o meu progresso e as minhas skills." <!-- sem1.md:54 -->
  - [sua fala: centelha, quem acendeu, converter]
- **slide 5 · Por dentro**
  - [sua fala: onde a Luzia vive e onde ficam os dados]
- **slide 6 · Método**
  - "porém a metodologia aplicada nessa prática ainda precisa ser refinada" <!-- cmp.md:251 -->
  - [sua fala: dados e cuidado com as pessoas]
- **slide 7 · Custo**
  - [sua fala]
- **fora do deck · Resultado (se perguntarem)**
  - "Com o histórico entre IAs, a Luzia sugeriu DDD 1/5 só porque a minha nota do capítulo 1 estava parada no vault do obsidian que eu pedi para entrar na triagem." <!-- sem2.md:40 -->
  - "O certo seria partir da minha autoavaliação, e quem sofre sou eu, com um mapa e um plano de estudo errados." <!-- sem2.md:40 -->
  - "se o plano de carreira não fizer diferença, eu mudo a ideia." <!-- sem1.md:54 -->
- **slide 8 · Visão**
  - "Ter visibilidade desse processo de aprendizagem também é um diferencial." <!-- cmp.md:216 -->
- **slide 9 · Sua vez**
  - "Eu, desenvolvedora Júnior 3 que quer chegar a Plena em 12 meses, rodo a Luzia no Claude Code com meus commits, notas, sessões com IA, currículo e GitHub, e ela me devolve centelhas […] e um mapa de níveis que me dizem o que praticar a seguir e atingir a meta traçada." <!-- sem2.md:38 -->

## a demo que a banca faz sozinha

O nível 5 da rubrica pede que o avaliador use sozinho e veja a técnica central processar **uma entrada que ele escolheu**. Por isso a tarefa começa com o assunto escolhido pela banca:

1. `/luzia:acender <assunto>` → 3 centelhas novas desse assunto;
2. `/luzia:converter <título>` (ou um pedaço do título) → a Luzia conduz a conversão; na 0.6, o painel também abre a sessão já pronta, pelo botão **Abrir no Claude Code**;
3. a pessoa responde; a Luzia guia até a pessoa dominar o conceito e a centelha acende sozinha, acesa por ela (dá para desfazer com **Não é minha**);
4. `/luzia:painel` → onde a centelha acendeu.

**O perfil da banca (sem dados da empresa):** a banca usa o meu Claude Code, mas a Luzia lê uma cópia do meu perfil, em `~/.luzia-banca`, criada por `python tools/perfil_banca.py --origem ~/.luzia --destino ~/.luzia-banca`. Os meus dados reais (`~/.luzia`) não são lidos nem alterados.
- **Sai da cópia:** entregas, commits, todas as análises da Luzia, o payload da última triagem, identidades do git, caminhos do repositório e do currículo, repositórios autorizados (assim ela não volta a ler o repositório da empresa), pedidos ao modelo, `runs.jsonl` e `.env`.
- **Fica:** a trajetória (Júnior 3 → Plena, 8% do caminho), os 9 prismas, as centelhas e os lúmens. Conferido em 07/12 com `hoje` e `entregas` (“Nenhuma entrega encontrada”).
- **Resta conferir à mão:** uma centelha e o plano mencionam “configuração por hospital” (palavra do domínio, sem nome de empresa ou cliente). O painel fica sem análises; o botão de gerar análise chama o modelo da sessão.
- **Para abrir na quarta:** feche o painel com os dados reais e rode `pwsh tools/banca.ps1`. O script confere a porta 8501, aponta a Luzia para a cópia e abre o Claude Code em `~/luzia-banca-demo`, um clone do código público da Luzia v0.5.1 (`7f8e0fd`). Antes era uma pasta vazia, mas as centelhas pedem "uma consulta deste repositório" e não haveria o que olhar; no código da Luzia há SQL com `JOIN` de verdade (`acoes.py`, `jogo.py`, `leituras.py`) e nada da empresa.
- **Se o Claude Code perguntar onde converter** ("sessão nova" ou "fazer aqui"), escolha **fazer aqui**: a banca fica na mesma tela.

### teste da tarefa · 07/12/2026

Feito pela IA numa **cópia** de `~/.luzia-banca` (apagada depois), Luzia v0.5.1 `7f8e0fd`, sem pessoa respondendo: o objetivo era ver se cada comando roda e quanto tempo leva, não a conversa. Números em `outputs/banca/medicao-luzia.jsonl` (rótulo `slide8-teste`).

| passo | resultado | Luzia (local) | modelo da sessão |
|:--|:--|--:|--:|
| `acender SQL` | 3 centelhas novas: plano de execução, validar carga com contagens e chaves, defender o JOIN | 0,45 s + 1,84 s | 26,2 s (subagente Claude Sonnet 5.5) |
| `converter 58a4` | mostra a centelha e o roteiro: uma pergunta por vez, rubrica 0–4 | 1,03 s | não chama |
| `registrar 58a4 --nota 3` | "a Luzia confirmou seu entendimento", pede o sim | 0,69 s | não chama |
| `confirmar 58a4` | +58 lm de luz própria, SQL 25% → 45%, trajetória 8% → 11% | 0,56 s | não chama |

Na 0.6 os mesmos passos usam o título: `/luzia:converter <título>` e a centelha acende sozinha quando a pessoa domina; o ensaio cronometrado na 0.6 fica registrado no item de conferência abaixo.

- **Cabe em 3 minutos?** Os comandos somam cerca de 30 s. O resto é a conversa: a Luzia pergunta, a pessoa responde, a Luzia avalia. Na demo, parar depois da primeira resposta se o tempo apertar.
- **Limite:** o tempo do modelo foi medido com Sonnet num subagente; na quarta, é o modelo da sua sessão do Claude Code, que pode ser mais lento (na triagem com Opus, 141 s em média).

**Antes de quarta, conferir:** [preencha]
- [x] os comandos da tarefa rodam na v0.5.1 com o perfil da banca (teste acima);
- [ ] rodar `pwsh tools/banca.ps1` uma vez e fazer a tarefa inteira com uma pessoa respondendo, cronometrando;
- [ ] o painel abre sem mostrar dados da empresa (nomes de módulos, tickets);
- [ ] a demo funciona sem a rede da sala, ou o plano B é o vídeo.

## o vídeo de reserva (1 a 2 min, a demo do começo ao fim)

1. Claude Code aberto no notebook; digitar `/luzia:acender` com um assunto.
2. Mostrar as 3 centelhas e converter uma, respondendo com as suas palavras.
3. Mostrar a avaliação e a centelha acesa por você (acendeu sozinha quando dominou; **Não é minha** desfaz).
4. Abrir o painel e mostrar onde ela acendeu.

Gravar sem cortes, sem dados da empresa na tela. Subir num link que abra sem login (YouTube não listado ou Google Drive com "qualquer pessoa com o link").
