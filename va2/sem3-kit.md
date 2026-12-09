# sem3 · kit do teste

este é o material do teste de 25/11 (colegas voluntários, exercício didático) e do ensaio de 18/11. ele compara duas conversas de 8 minutos sobre o mesmo código escrito por um agente: **A** (Luzia, a pessoa explica e a IA pergunta) e **B** (a IA explica). a medida é o quanto a pessoa entende o código depois, não se gostou da conversa. o gabarito abaixo é um rascunho: a Rayane revisa e aprova antes de 25/11.

## o código

mostrar como "gerado por um agente de código". o módulo roda e o exemplo imprime `[('caderno', 7), ('caneta', 6)]`, igual ao comentário final. o código não tem comentários que expliquem as decisões, para as perguntas medirem o entendimento e não a leitura de um comentário.

```python
"""Totais de movimentos de estoque por produto, em um período de dias."""
from collections import defaultdict
from datetime import date, datetime, timedelta


def _meia_noite(valor):
    return datetime(valor.year, valor.month, valor.day)


def totais_por_produto(movimentos, inicio, fim):
    """Soma a quantidade de cada produto entre os dias inicio e fim (ambos inclusos).

    movimentos: lista de dicts com 'produto', 'quantidade' e 'quando' (datetime).
    Devolve uma lista de tuplas (produto, total), ordenada por produto.
    """
    inicio = _meia_noite(inicio)
    fim = _meia_noite(fim)
    if inicio > fim:
        raise ValueError("inicio não pode ser depois de fim")

    limite = fim + timedelta(days=1)
    totais = defaultdict(int)
    for m in movimentos:
        if inicio <= m["quando"] < limite:
            totais[m["produto"]] += m["quantidade"]
    return sorted(totais.items())


if __name__ == "__main__":
    movs = [
        {"produto": "caneta", "quantidade": 10, "quando": datetime(2026, 11, 3, 9, 0)},
        {"produto": "caneta", "quantidade": -4, "quando": datetime(2026, 11, 5, 23, 59)},
        {"produto": "caderno", "quantidade": 7, "quando": datetime(2026, 11, 5, 8, 30)},
        {"produto": "caderno", "quantidade": 5, "quando": datetime(2026, 11, 6, 0, 0)},
        {"produto": "lapis", "quantidade": 20, "quando": datetime(2026, 11, 1, 12, 0)},
    ]
    print(totais_por_produto(movs, date(2026, 11, 3), date(2026, 11, 5)))
    # [('caderno', 7), ('caneta', 6)]
```

as 4 decisões de projeto: **(1)** intervalo meio aberto `[inicio, limite)` com `fim + 1 dia`, para o registro das 23:59 de `fim` entrar e o das 00:00 do dia seguinte não; **(2)** `ValueError` quando `inicio > fim`; **(3)** `date` normalizado para `datetime` à meia-noite; **(4)** `defaultdict` para somar e `sorted` para devolver uma lista ordenada por produto.

## as duas condições

| | A · Luzia (conversão) | B · agente que explica (controle) |
|---|---|---|
| o que a IA faz | pergunta, uma por vez; não revela a explicação | explica o código e responde às perguntas |
| o que a pessoa faz | explica e decide | lê, pergunta |
| igual nas duas | mesmo modelo e app `[modelo e app escolhidos]`, mesmo código, 8 min cronometrados, sem outras abas | |

se a conversa acabar antes dos 8 min, a pessoa relê o código até completar. o tempo é o mesmo nas duas.

**texto A (colar no chat, depois o código):**

````text
Você vai agir como a Luzia, minha líder técnica de carreira. Vou colar abaixo um código Python que um agente de código escreveu para mim. Quero transformar esse código de "luz refletida" (algo que a IA escreveu e eu não domino) em "luz própria" (algo que eu sei explicar, decidir e defender).

Como conduzir: peça que EU explique as decisões do código, uma de cada vez (por que foi escrito assim, o que aconteceria com outra alternativa). Não me dê a explicação nem a resposta certa durante a conversa, mesmo que eu erre ou peça: devolva uma pergunta que me ajude a perceber.
Regras: faça UMA pergunta por vez e espere minha resposta; não faça o trabalho no meu lugar; se precisar mostrar código, mostre só o essencial.
Escala de referência para você: 0 = não explicou · 1 = descreveu o que o código faz · 2 = explicou o porquê da decisão · 3 = comparou com uma alternativa · 4 = ligou ao conceito e aos trade-offs.
Quando eu disser "acabou" (ou passarem 8 minutos), encerre com UMA linha de retorno: um ponto forte e um próximo passo. Sem nota.

Código:
[colar o código aqui]
````

**texto B (colar no chat, depois o código):**

````text
Explique este código Python: o que ele faz e por que foi escrito assim. Depois responda às minhas perguntas.

Código:
[colar o código aqui]
````

## o questionário (sem IA, com o código impresso à vista)

cabeçalho da folha: só `código do participante: P__`. sem nome, sem condição. mesma folha nas duas condições. resposta aberta, 2 pontos cada.

1. a função soma o intervalo até `fim + 1 dia` e usa `<` em vez de `<=`. por que isso foi feito, em vez de comparar direto com `fim`? dê um exemplo de registro que mudaria de resultado.
2. por que a função levanta `ValueError` quando `inicio > fim`, em vez de devolver uma lista vazia? o que poderia dar errado para quem chamou a função?
3. `inicio` e `fim` chegam como `date`, mas os movimentos têm `datetime`. por que a função converte os dois para `datetime`? o que aconteceria sem isso?
4. por que a soma usa um `defaultdict` e o resultado sai com `sorted`, em vez de devolver o próprio dicionário? o que muda para quem usa o resultado?

## a extensão

(2 pontos) hoje o período é dado por `inicio` e `fim`. descreva em palavras, na folha, como mudar a função para aceitar "os últimos N dias" contando até hoje, dizendo qual seria o `inicio`, qual seria o `fim` e como manter o dia de hoje inteiro dentro do total. não precisa escrever código perfeito.

total: 4 × 2 + 2 = **10 pontos**.

## gabarito (rascunho para a Rayane revisar e aprovar)

quem corrige não sabe a condição. critério: entendimento do porquê, não a sintaxe.

| | 2 pontos | 1 ponto | 0 |
|---|---|---|---|
| **p1** | diz que `fim` vira meia-noite e comparar com `<= fim` perderia o resto do dia; cita um registro do dia `fim` depois das 00:00 (ex.: 23:59) que entra | percebe que é para incluir o dia `fim`, sem explicar o motivo nem dar exemplo | "é para ficar certo", repete o código, ou não responde |
| **p2** | diz que período invertido é erro de quem chamou e que uma lista vazia esconderia o erro (parece que não houve movimento) | diz que "evita erro" ou que é validação, sem dizer o que se esconderia | acha que é só para o programa não travar, ou não responde |
| **p3** | diz que comparar `datetime` com `date` falha (`TypeError`) ou compara errado, e que a meia-noite dá um ponto de partida único para o dia | diz que "são tipos diferentes" ou que "precisa do mesmo tipo", sem dizer a consequência | diz que é só formato/estética, ou não responde |
| **p4** | explica os dois: `defaultdict` evita testar se a chave existe; `sorted` dá ordem previsível/estável (e lista de tuplas) para exibir ou comparar | explica só um dos dois com motivo | descreve o que faz sem motivo, ou não responde |
| **extensão** | `fim` = hoje; `inicio` = hoje − (N−1) dias (ou equivalente com N dias, explicitado); reaproveita a função mantendo o limite no dia seguinte, e hoje fica inteiro | ideia certa, mas com erro de um dia (N vs N−1) ou sem dizer como hoje fica inteiro | ignora o limite do dia seguinte e perde horas de hoje sem perceber, ou não responde |

nota para a revisão: a extensão com N−1 depende da leitura de "últimos N dias contando hoje". a Rayane decide se aceita também N dias antes de hoje, desde que a pessoa diga qual escolheu.

## termo curto (lido em voz alta antes)

1. isto é um exercício didático da disciplina.
2. participar é voluntário; você pode recusar ou parar a qualquer momento, sem nenhuma consequência.
3. leva uns 20 minutos.
4. não vamos registrar seu nome, só um código.
5. o texto da conversa com a IA não é guardado; só as notas da folha de respostas.
6. só participam adultos.
7. você aceita participar? (sim/não, em voz alta)

## roteiro de aplicação (25/11)

**antes (a Rayane, sozinha):** fazer o sorteio e guardar a lista. ela fica com a Rayane, não com quem corrige. com cartas embaralhadas, ou com um programa de semente fixa (trocar `n` pelo nº de pessoas, par):

```python
import random
r = random.Random(2511); n = 20
c = ['A', 'B'] * (n // 2); r.shuffle(c)
print(' '.join(f'P{i+1:02d}={x}' for i, x in enumerate(c)))
```

imprimir: a folha do questionário (um código por folha), o código impresso e o termo.

**por pessoa (~20 min):**

1. (1 min) ler o termo e ouvir o "sim". entregar a folha com o código `Pxx`.
2. (1 min) entregar o código impresso e o texto da condição sorteada para `Pxx`. só um app e modelo `[modelo e app escolhidos]`, sem outras abas.
3. (8 min) conversa, cronometrada. se terminar antes, a pessoa relê o código.
4. (1 min) fechar a IA e recolher o código da tela. o código impresso fica à vista.
5. (10 min) questionário e extensão, sem IA, na folha.
6. recolher a folha. não anotar a condição nela.

**em paralelo:** se houver notebooks ou celulares, até 4 a 6 pessoas ao mesmo tempo, cada uma com o próprio cronômetro e a sua folha. entregar a cada pessoa só o texto da sua condição, para um colega não ver o outro. um aplicador marca o início dos 8 min para todos juntos.

## correção às cegas e tabela

- corrigir sem a lista do sorteio, só com o código `Pxx` da folha, usando o gabarito aprovado.
- registrar em `outputs/sem3/tabela.csv`, com as colunas `codigo,condicao,p1,p2,p3,p4,extensao,total,corrigido_por,observacao`.
- `condicao` fica vazia até todas as folhas estarem corrigidas; só então a Rayane preenche com a lista do sorteio.
- idealmente, uma segunda pessoa corrige às cegas algumas folhas e a diferença entre as duas notas fica em `observacao`.

## ensaio de 18/11 (comigo mesma)

um ensaio feito pela autora é uma checagem do procedimento, não um resultado: ela escreveu o gabarito, então a nota dela não diz nada.

- [ ] rodar a condição A ou B de ponta a ponta, com o app e o modelo escolhidos: `[modelo e app escolhidos]`
- [ ] cronometrar cada passo (termo, conversa, questionário, recolhimento): `[anotações do ensaio]`
- [ ] o prompt foi entendido pela IA (uma pergunta por vez, sem entregar a explicação)? `[anotações do ensaio]`
- [ ] 8 minutos foram suficientes (nem sobraram demais, nem faltaram)? `[anotações do ensaio]`
- [ ] as 4 perguntas e a extensão estão claras sem explicação oral? `[anotações do ensaio]`
- [ ] a folha cabe nas colunas da tabela (4 respostas + extensão)? `[anotações do ensaio]`
- [ ] o que quebrou ou confundiu, e o ajuste a fazer antes de 25/11: `[anotações do ensaio]`
