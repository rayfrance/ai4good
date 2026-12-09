# sem3 · Rayane Thaís Gomes de Lima France

> roteiro do [seminário · iteração 3, como vai ser o teste](https://lucassf.pages.dev/ai4good/artefatos/4-seminario-teste). de 4 a 6 slides, de 5 a 7 minutos. em cada slide: o que aparece, o que você fala e quanto tempo leva. o teste roda em 25/11, em sala; o resultado vai para o pitch de 02/12.

**link dos slides:** [abrir a apresentação (PowerPoint online)](https://view.officeapps.live.com/op/view.aspx?src=https%3A%2F%2Fraw.githubusercontent.com%2Frayfrance%2Fai4good%2Ffeature%2Fva2-sem3%2Foutputs%2Fsem3_teste.pptx) · [baixar o .pptx](https://github.com/rayfrance/ai4good/raw/feature/va2-sem3/outputs/sem3_teste.pptx) · gerados por `tools/build_sem3_pptx.py`

**o commit da regra (até 18/11):** [preencher com o hash depois do commit] · este arquivo, com as quatro frases e o que conta como passou, caiu e inconclusivo.

**a máquina e a versão:** o meu notebook (`Intel64 Family 6 Model 186 Stepping 3 · Windows 11 · 12 CPUs · 16 GiB RAM · Python 3.14.3`). O material do teste está em [`va2/sem3-kit.md`](sem3-kit.md); a tabela em branco em [`outputs/sem3/tabela.csv`](../outputs/sem3/tabela.csv). O prompt da condição Luzia é o prompt de conversão da Luzia (`acoes.prompt_completo`, em [`code/luzia/acoes.py` no commit `f7e6dfe`](https://github.com/rayfrance/ai4good/blob/f7e6dfe/code/luzia/acoes.py)), adaptado para colar em qualquer chat: no fim ele dá uma linha de retorno, sem nota (a nota da própria Luzia não entra na medida).

**a ética:** exercício de ensino com pessoas (Res. CNS 510/2016, art. 1º, parágrafo único, VIII). Quem participa é colega voluntário(a) maior de idade, ouve o termo curto do kit e aceita; pode recusar ou desistir a qualquer momento, sem prejuízo; ninguém é identificado (cada folha tem só um código). Nada de menores de idade. O que se guarda: só o código, a condição e as notas; nenhum nome, nenhum texto da conversa.

## as quatro frases, sem IA

1. **o competidor:** [sua escrita] *quem é a alternativa mais forte, como ela mede o resultado e o número dela, com a fonte.*
2. **o que quero mostrar:** [sua escrita] *"quero mostrar que a minha ideia melhora ___ para ___, comparada a ___"; o número que mostra isso, quanto ele precisa dar, e quando não vai dar para saber.*
3. **a comparação:** [sua escrita] *quem entra, quantos, o que cada um faz, e o que fica igual entre as duas condições.*
4. **o caminho até o pitch:** [sua escrita] *o que já está pronto, o que roda no dia 25, e o plano B.*

### a regra, decidida antes (vale para as duas condições)

| resultado | o que conta |
|:--|:--|
| **passou** | [sua escrita] |
| **caiu** | [sua escrita] |
| **inconclusivo** | [sua escrita] |

## slide 1 · o competidor · [__] s
- **o que aparece:** o artigo [(Im)Paired Programming: Coding Agents Improve Productivity but Harm Understanding](https://arxiv.org/abs/2607.26375) (Balepur, Baumler, Chen, Choi, Rudinger e Boyd-Graber, preprint arXiv de 29/07/2026) e os dois números de compreensão.
- **a medida e o número do competidor (com o link):** compreensão medida por 12 perguntas de múltipla escolha sobre o próprio código (6 de lembrança e 6 de raciocínio), mais uma tarefa de extensão de 20 min. Na pergunta sobre **o propósito de um trecho** (raciocínio), quem usou o agente que edita o código acertou **0,630 ± 0,057**, e quem usou o chatbot que só dá trechos curtos acertou **0,860 ± 0,052** (p = 0,004; Tabela 7, Apêndice A.9.2). Em **reconhecer o próprio código**: 0,593 contra 0,960. Condições: 54 estudantes de computação de duas universidades dos EUA (59 recrutados, 5 cortados nas checagens de atenção; Seção 3.5), sorteados entre as duas condições, com GPT-4.1 nas duas, numa tarefa de site de 50 min (Seção 3.2). O agente é o jeito de hoje: ele faz, e a pessoa entende menos. Na autoavaliação ("entendo como meu código funciona", de 1 a 5) a diferença é menor: 3,3 contra 4,2 (Tabela 3). Ressalvas: o artigo não diz se o "±" é desvio ou erro padrão, nem quantos ficaram em cada condição; a média geral de compreensão só aparece em figura (Figuras 1 e 4), por isso cito só os números escritos no texto.
- **o que este número não decide:** a medida dele (múltipla escolha, site em HTML/JS/CSS) não é a minha (perguntas abertas e uma extensão, num módulo Python). O número dele mostra o tamanho do problema; não é a linha que eu preciso bater.
- **o que digo:** [sua escrita]

## slide 2 · o que quero mostrar e como vou medir · [__] s
- **o que aparece:** a frase 2 e o número que decide.
- **o alvo:** entender o código que o agente escreveu, medido sem IA: 4 perguntas sobre o código e 1 extensão pequena, de 0 a 10 pontos, com gabarito escrito antes (detalhe no kit).
- **passou, caiu e inconclusivo, com os números:** os da tabela acima.
- **o que digo:** [sua escrita]

## slide 3 · como será a comparação · [__] s
- **o que aparece:** o esquema, com as duas condições lado a lado.
- **quem entra:** colegas voluntários da turma, em 25/11, em sala; a condição de cada um sai de um sorteio feito antes (detalhe no kit).
- **as condições:** **A · Luzia:** o mesmo modelo, com o prompt de conversão da Luzia (a pessoa explica, a Luzia pergunta, uma coisa por vez). **B · agente que explica:** o mesmo modelo explica o código e a pessoa lê e pergunta à vontade.
- **o que fica igual:** o mesmo código, o mesmo modelo, o mesmo tempo de conversa (8 min), o mesmo questionário, a mesma correção às cegas.
- **o gabarito:** no kit, revisado e aprovado por mim antes do dia 25 (o que vale 2, 1 e 0 em cada pergunta); a correção é às cegas (a folha só tem o código; a condição fica numa lista separada até o fim da correção).
- **o que digo:** [sua escrita]

## slide 4 · como chegar ao pitch com resultado · [__] s
- **o calendário:**

| data | o que |
|:--|:--|
| 18/11 | commit da regra (este arquivo) e ensaio do procedimento comigo mesma |
| 19 a 24/11 | ajustes do kit pelo que o ensaio mostrou; sorteio das condições; folhas impressas |
| 25/11 | execução em sala com os colegas voluntários |
| 27/11 | conferência: correção às cegas e revelação das condições |
| até 02/12 | tabela e resultado (passou, caiu ou inconclusivo) para o pitch |

- **o que já está pronto:** o kit ([`va2/sem3-kit.md`](sem3-kit.md)): o código, os dois textos das condições, o questionário, a extensão, o gabarito, o termo curto, o roteiro de aplicação, o sorteio com semente fixa e a ficha da correção às cegas; e a tabela em branco.
- **o teste pequeno (ensaio de 18/11):** [preenchido depois do ensaio: o que quebrou e quanto tempo levou]
- **o plano B:** se a rede ou o modelo falhar, as duas condições rodam no mesmo provedor alternativo, para as duas ficarem iguais; se vierem poucas pessoas, o resultado é declarado inconclusivo, com o número de participantes.
- **o que digo:** [sua escrita]

## slide 5 · fecho (opcional) · [__] s
- **o que aparece:** o que o teste responde e o que ele não responde.
- **o que digo:** [sua escrita]

## tempo total cronometrado
- 1ª passada: [__ min __ s] · 2ª passada: [__ min __ s]

## ensaio cético
- **a pergunta mais difícil:** [sua escrita]
- **o que mudei por causa dela:** [sua escrita]
