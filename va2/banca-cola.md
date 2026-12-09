# cola de fatos para a banca · 09/12/2026

> [!note] Montagem assistida por IA (Claude Code, 09/12/2026), a pedido da autora
> Esta cola **não é a fala**. Ela reúne só os números do deck, de onde eles vêm e onde está a resposta para as perguntas previsíveis. A fala é da Rayane (`banca.md`). Nenhum número foi criado aqui: todos vêm das folhas citadas.

## números de cada slide

| slide | número | de onde vem |
|:--|:--|:--|
| 2 | 0,63 de acerto com o agente que edita o código; 0,86 com o chatbot de trechos; p = 0,004 | 54 estudantes, GPT-4.1 nas duas condições. Balepur et al., 2026, preprint arXiv:2607.26375, Tabela 7 (`sem3.md`, slide 1) |
| 3 | Pear, e From Junior to Senior (Feng, Yun e Wang, CHI 2026) | `cmp.md` § 3 e § 4; `sem1.md` |
| 5 · por dentro | 8 comandos, 2 skills, 12 hooks; ~13,8 mil linhas de Python/JS; um SQLite por contexto | código da Luzia v0.6.0; lista em `banca-apoio.md`, "Detalhamento técnico" |
| 7 | triagem: 150,7 s no total (Luzia 9,7 s + modelo 141,0 s); de 93 a 208 s; pico de 57,5 MiB | média de 3 triagens em 07/12, v0.5.1 `7f8e0fd`, `tools/medir_luzia.py`; tabela em `banca.md` |
| 7 | a estimativa anterior era ~13 s e ~300 MiB | `flx.md`, anexo (estimativa de 11/11, versão Gemini) |
| fora do deck | H1, sem o currículo: Δ 0,00 (passou); H2, sem o histórico das IAs: Δ 0,43 < 0,50 (caiu); H3: 1 de 28 skills só com fonte estática (passou) | `exp.md` § 5; `outputs/exp/piloto-resultado.md`, gerado por `tools/piloto_exp.py`; 9 triagens, 3 por condição, sem pessoas |
| 9 | os comandos da tarefa somam cerca de 30 s; acender levou 26,2 s com Sonnet | teste de 07/12 em `banca.md` |
| (custo) | Pro R$ 110 por mês, sem custo extra de API; por API seriam R$ 36,26 por mês (Opus) ou R$ 18,13 (Sonnet), **estimados** | `flx.md` § 2 e `tools/custo_flx.py`, com os preços e a PTAX de 07/12 |

## perguntas previsíveis e onde está a resposta

| pergunta da banca | onde olhar | o fato |
|:--|:--|:--|
| "O teste com pessoas rodou?" | `exp.md` § 1 (E1), `banca-apoio.md` | Não rodou. O desenho está em `sem3-kit.md`, e `outputs/sem3/tabela.csv` está vazia. |
| "Então o que mostra o resultado?" | `exp.md` § 5 | Mostra que a triagem é estável sem o currículo e que o histórico das IAs pesa menos que o limiar. **Não mostra** se a Luzia melhora a compreensão ou a carreira. |
| "Qual é a linha de base?" | `exp.md` § 2 | A condição A (todas as fontes), comparada a C (sem currículo) e D (sem histórico). Com pessoas, seria um agente que explica o código, com o mesmo modelo. |
| "Como você cuidou das pessoas?" | `exp.md` § 4; guia do sem3 | O piloto foi sem pessoas. O E1 previa voluntários, um termo curto e nenhuma identificação (Res. CNS 510/2016, exercício de ensino). |
| "Dá para repetir?" | `exp.md` § 5 | `tools/piloto_exp.py preparar / extrair / analisar` e o hash SHA-256 em `outputs/exp/pre-registro.txt`. |
| "As hipóteses foram fixadas antes?" | `exp.md` (nota do topo) | Por hash SHA-256 às 20h04 de 07/12, não por commit (o commit foi bloqueado). Está declarado assim. |
| "O que deu errado?" | `exp.md` § 5 | A triagem real rodou **sem currículo** e sem avisar, porque o arquivo tinha sumido; e a autoavaliação não está gravada, então não há gabarito. |
| "Quanto custa?" | `flx.md` § 2 | R$ 0 a mais para quem já tem a assinatura. Por API, de R$ 18 a 36 por mês, estimados. |
| "Onde ficam os dados?" | `flx.md` § 3 | Na máquina da pessoa. Vai ao modelo da sessão só o que o pedido leva. Falta um comando para apagar. |
| "Por que um plugin e não um app?" | slide 9 | Ela usa o modelo da sessão do Claude Code e parte da triagem feita com os dados da pessoa. |
| "E na empresa, isso não vira vigilância?" | `docs/handoffs/entregas-finais.md`, visão de futuro | A pessoa escolhe o que leva ao gestor no dossiê. Proposta não testada. |
| "Como a Luzia sabe que a centelha é minha?" | `docs/specs/2026-12-09-contextos.md` (repositório da Luzia) | Ela lê a sessão com o modelo da própria sessão; só passa a ser sua quando você decidiu ou explicou (confiança ≥ 0,8), mostra o porquê e você desfaz com Não é minha. |

## antes de abrir a demo (conferido pela IA em 09/12, 03h)

- **Clone e perfil:** o clone `~/luzia-banca-demo` já existe, em `7f8e0fd`. Com o perfil da banca, `diagnostico` e `hoje` rodam (Júnior 3 → Plena, 8%, 25 centelhas, 1057 lm).
- **Painel da banca:** abriu e mostra só títulos técnicos genéricos (C#, SQL, AppService, Razor, NOLOCK…), sem tickets e sem nome de empresa. Sobram palavras do domínio ("configuração por hospital", "descrição SUS", "lateralidade"). O painel foi fechado depois.
- **Na hora:** feche o painel dos dados reais e rode `pwsh tools/banca.ps1`.
- **Na 0.6:** a centelha é chamada pelo título (`/luzia:converter <título>`); o painel abre a sessão pronta por **Abrir no Claude Code**; se perguntarem sobre "luz própria", ela é o total em lm das centelhas acesas por você.
