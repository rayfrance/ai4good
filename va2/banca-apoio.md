# Apoio à fala · texto que saiu dos slides

> Texto dos slides anteriores, escrito com IA a partir das frases da autora. Serve de apoio; a fala é da autora.

As frases entre aspas são da autora e estão copiadas sem alteração. O restante foi escrito com IA para os slides e saiu do deck para virar apoio à fala. Números em `tools/build_banca_deck.py` e nas medições de `tools/medir_luzia.py`.

## 1 · Capa

- Luzia: a líder técnica de carreira dentro do agente de código.
- Plugin do Claude Code · v0.6.0 · código aberto.
- Rayane France · AI4Good · UFRPE 2026.2 · 09/12/2026.

## 2 · O problema e quem sofre

- Título anterior: Com a IA fazendo a maior parte das tarefas, quem programa entrega o que não domina.
- Citação completa (no slide ficou só o trecho final):
  “[…] com a mudança de paradigma na programação, em que a maior parte das tarefas é feita com inteligência artificial, a presença e o acompanhamento de um líder técnico tornaram-se escassos.”
- Citação que saiu:
  “A oportunidade de adquirir habilidades acaba sendo mais escassa, uma vez que quem as executa são as ferramentas.”
- Evidência: acerto ao explicar o propósito de um trecho do próprio código: 0,63 com o agente que edita o código × 0,86 com o chatbot que só dá trechos (p = 0,004). 54 estudantes, GPT-4.1 nas duas condições. Balepur et al., 2026, *(Im)Paired Programming*, arXiv:2607.26375, Tabela 7.
- Quem sofre: profissionais técnicos que trabalham o dia todo com um agente de código.

## 3 · O que já existe e a ideia óbvia que ficou de fora

- Pear (produto mais próximo, github.com/MitchTheStonky/pear): observa o agente no repositório e ensina nas pausas, mas ensina o código da sessão, sem plano de carreira.
  “Achei o Pear muito parecido com a minha ideia, mas ele se restringe ao código que está sendo construído.”
- From Junior to Senior (Feng, Yun e Wang, CHI 2026, doi:10.1145/3772318.3791642): mostrou que juniores oscilam entre depender demais da IA e evitá-la, e que seniores têm o olhar para guiá-los. Mas não construiu nem testou um mentor.
- A Luzia:
  “A proposta é que o mentor atue como um líder técnico responsável pelo desenvolvimento do usuário”, ligada à meta de carreira que a pessoa declara.
- A ideia óbvia deixada de lado: mais um tutor do código da sessão. Por quê: o código muda a cada tarefa; a carreira é o que fica. A Luzia mede o que é seu rumo à meta.
- “Mas a ideia não é retroceder e ser contra a adoção do uso de IA.”

## 4 · Como funciona

Os cinco passos, como estavam:

1. **Centelha:** um conceito que apareceu no seu trabalho com o agente; vale N lm. Exemplo: .NET · vale 70 lm · acesa pelo agente.
2. **Quem acendeu:** a Luzia lê a sessão com o modelo da própria sessão (sem chave de API) e decide se foi o agente ou você.
3. **Converter:** você explica o porquê; a Luzia guia (explica, dá dicas, faz praticar) até você dominar, e a centelha acende sozinha, acesa por você. “Não é minha” desfaz.
4. **Luz própria por prisma:** soma em lm rumo ao alvo de cada skill da meta. Exemplo: luz própria 340 lm · refletida 1057 lm · alvo 600 lm.
5. **Dossiê:** evidências do que é seu, para o líder ou o PDI.

- Faixa de características: plugin do Claude Code · modelo da sessão, sem chave de API · dados na sua máquina · contextos separados: emprego, freela, estudo.
- Citação que saiu:
  “Captura oportunidades de desenvolvimento de habilidade e aprimoramento da carreira, estimulando a internalização dos domínios necessários […] para que o usuário tenha propriedade intelectual do que está produzindo na sessão/projeto”

## 5 · Como foi feito e como repetir

- **De onde vêm os dados:** triagem com currículo, GitHub, commits e o histórico do Claude Code só das pastas do contexto; a pessoa declara a meta (ex.: Júnior 3 → Plena).
- **Cuidado com as pessoas:** tudo fica na máquina da pessoa. Contextos isolados (emprego, freela, estudo); um hook bloqueia ler pastas de outro contexto. Nada vai ao gestor sem prévia. “Não é minha” desfaz qualquer luz automática. Nomes de empresa nunca vão para o repositório. Sem pessoas no teste ainda.
- **Como repetir:** instalar em 2 linhas (`/plugin marketplace add rayfrance/luzia` e `/plugin install luzia@luzia`); código aberto em github.com/rayfrance/luzia (v0.6.0, commit 8adf3f1); 613 testes automatizados + 5 de ponta a ponta no navegador (Playwright); medição em `tools/medir_luzia.py`.
- Citação que saiu:
  “porém a metodologia aplicada nessa prática ainda precisa ser refinada”

## 6 · Quanto custa

- Título anterior: Leve: a Luzia roda local; o tempo do modelo é o da sessão.
- Medição de 09/12/2026, Luzia v0.6.0 (8adf3f1), 3 repetições, notebook Windows 11, 12 CPUs, 15,7 GiB RAM.
- Tempo médio por comando da tarefa da banca: hoje 0,56 s; centelhas 0,42 s; converter 0,53 s; registrar 0,50 s; confirmar 0,57 s. Tarefa inteira ≈ 2,6 s. Pico de memória ≈ 33 MiB por comando.
- Linha de base: estimativa feita antes de medir, para a versão que chamava o modelo por API: ~13 s e ~300 MiB por execução.
- Por quê: na 0.6 os comandos não chamam modelo; são Python local lendo um SQLite. O que chama modelo (acender centelhas, ler a sessão) usa o modelo da própria sessão do Claude Code, sem chave de API; esse tempo é o do modelo. Na versão anterior, uma triagem completa levou 150,7 s, dos quais 141,0 s eram do modelo (média de 3, 07/12/2026, v0.5.1).

## 7 · Visão: mão dupla na empresa

- Para o colaborador (no slide ficou só um trecho):
  “A Luzia pode ajudar o colaborador a aprender enquanto usa IA, evitando o débito técnico que surge com o uso massivo dessa tecnologia.”
- Para o gestor (no slide ficou só um trecho):
  “Também oferece ao gestor uma visão clara da evolução do projeto e dos colaboradores, permitindo avaliar se o investimento em produtividade está realmente gerando resultados.”
- Citação que saiu:
  “é estimular o uso de forma funcional e produtiva, de forma que as pessoas usem verdadeiramente ao seu favor e sem a falsa ilusão de poder que a IA traz.”
- Proposta, não implementada nem testada. A pessoa escolhe o que leva ao gestor, pelo dossiê.

## 8 · Sua vez · 3 minutos

Passos completos:

1. No meu Claude Code, digite `/luzia:acender` e um prisma que você escolher (SQL, C#, JavaScript, Testes e Qualidade…).
2. A Luzia acende 3 centelhas. Escolha uma e digite `/luzia:converter` com o título dela (ou um pedaço).
3. Responda com as suas palavras. A Luzia guia até você dominar; quando domina, a centelha acende sozinha, acesa por você.
4. Abra `/luzia:painel` e veja a centelha acesa por você e a luz própria do prisma.

- O que observar: a técnica central avaliando a sua resposta, sobre o prisma que você escolheu.
- Por que no meu notebook: a Luzia é um plugin que vive no Claude Code de quem a usa e parte da triagem da pessoa; por isso você usa o meu, num perfil de demonstração.
- Se a demo travar: vídeo de reserva.

## Fora do deck · se perguntarem sobre resultados

- Ainda não dá para afirmar que a Luzia melhora a compreensão do código.
- O teste com pessoas não rodou: Luzia × um agente que explica o código, mesmo modelo, 8 min, 4 perguntas + uma extensão sem IA, 0 a 10 pontos, correção às cegas. É a próxima medida.
- Piloto técnico de ablação, sem pessoas (9 triagens, 07/12/2026, versão anterior 0.5.1), com hipóteses fixadas antes de rodar:
  - Sem o currículo: nenhum nível mudou (passou).
  - Sem o histórico das IAs: os níveis caíram 0,43 ponto, abaixo do limiar de 0,5 (não passou). A memória viva pesa menos do que a regra promete.
- A falha que eu já vi:
  “Com o histórico entre IAs, a Luzia sugeriu DDD 1/5 só porque a minha nota do capítulo 1 estava parada no vault do obsidian que eu pedi para entrar na triagem.”
  “O certo seria partir da minha autoavaliação, e quem sofre sou eu, com um mapa e um plano de estudo errados.”
- O que mudou na 0.6 por causa disso: a luz própria não vem mais de palavra citada; a Luzia lê a sessão e a centelha acende sozinha quando a pessoa domina o conceito e ela pode desfazer (“Não é minha”).

## Detalhamento técnico (para perguntas)

> [!note] Síntese assistida por IA a partir do código da Luzia v0.6.0 (`luzia/hooks/hooks.json`, `lz.py`, `observer.py`, `porteiro.py`), conferida em 09/12/2026. Serve de apoio; a fala é da autora.

**Tamanho:** cerca de 13,8 mil linhas de Python/JS. Código aberto em github.com/rayfrance/luzia.

### Onde vive (plugin do Claude Code)

- **8 comandos:** `/luzia:hoje`, `/luzia:painel`, `/luzia:centelhas`, `/luzia:acender`, `/luzia:converter`, `/luzia:entregas`, `/luzia:dossie`, `/luzia:contexto`.
- **2 skills:** `luzia-mentor` (a líder técnica no chat: próximos passos, centelhas, dossiê) e `luzia-observador` (como responder aos avisos que os hooks põem no contexto).
- **12 hooks** e a **statusline** (linha da Luzia no rodapé do Claude Code).

### Núcleo em Python (o `lz.py` despacha)

- **porteiro / contextos:** diz de qual contexto é a pasta (emprego, freela, estudo) e barra o que não é de contexto nenhum; garante o isolamento.
- **observer:** trata os eventos dos hooks.
- **leitura:** lê a sessão em segundo plano com `claude -p` isolado, usando o modelo da própria sessão, e decide quem acendeu cada centelha.
- **agente / pedidos:** pedidos ao modelo da sessão feitos pelo chat (sem chave de API).
- **jogo:** centelhas, lúmens e luz própria.
- **triage:** a triagem (currículo, GitHub, commits e o histórico do Claude Code só das pastas do contexto).
- **entregas:** entregas reais detectadas no git.
- **cli:** os comandos.
- **server + painel:** painel em HTML/JS servido localmente (http://localhost).

### Os 12 hooks (todos chamam `lz.py observer`)

| evento | o que faz |
|:--|:--|
| SessionStart | mostra o contexto, o título da sessão aberta pelo painel, as boas-vindas e o que retomar |
| UserPromptSubmit | sinaliza a leitura da sessão, a fila do painel e os avisos |
| PreToolUse | portão de contextos: decidido só pelo registro de contextos, sem abrir o banco; é o que impede ler pastas de outro contexto |
| PostToolUse | luz refletida quando o agente aplica um conceito da trajetória (só em código; no Bash, só `git commit`) |
| PostToolUseFailure | o mesmo erro de Bash/PowerShell duas vezes vira convite a entender a causa |
| Stop | mostra o cartão da centelha da sessão e dispara a leitura em segundo plano |
| SubagentStart | enquanto o agente trabalha, sugere tornar sua uma centelha (no máximo a cada 20 min) |
| TaskCreated | o mesmo convite do SubagentStart |
| PreCompact | a conversão em andamento sobrevive ao resumo; a leitura final roda antes |
| SessionEnd | marca o fim da sessão e força a última leitura |
| CwdChanged | portão de contextos ao trocar de pasta (registro de contextos, sem abrir o banco) |
| UserPromptExpansion | portão de contextos nos comandos `/luzia:*` (registro de contextos, sem abrir o banco) |

A ação exata de CwdChanged e UserPromptExpansion além do portão de contextos não foi conferida linha a linha.

### Dados

- Um SQLite `luzia.db` **por contexto**, em `~/.luzia/contextos/<id>/`.
- Tabelas principais: `avanco` (as centelhas), `avanco_evento` (histórico de estados), `lumen`, `prisma`, `trajetoria_versao`, `entrega`, `fila`, `leitura`, `sessao_evento`.
- Fora do banco: `contextos.json` (registro de pastas por contexto) e `runs.jsonl` (custo das execuções).
- Nada sai da máquina; o modelo é o da sessão do Claude Code, sem chave de API.

### Fluxo de uma conversão

1. `/luzia:converter <título>` mostra a centelha e o roteiro.
2. O roteiro vai ao modelo da sessão, que pergunta, dá dicas e avalia de 0 a 4.
3. A nota é registrada.
4. Quando a pessoa domina, a centelha acende automaticamente (sem confirmação).
5. A centelha em `avanco` passa ao estado `propria` (acesa por você) e os lúmens entram em `lumen`, somando na luz própria do prisma.
