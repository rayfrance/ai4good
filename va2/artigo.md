# artigo · Rayane Thaís Gomes de Lima France

> registro do artefato [artigo](https://lucassf.pages.dev/ai4good/artefatos/6-artigo): o esqueleto do artigo inteiro, marco a marco. o texto
> do artigo mora no Overleaf; aqui ficam o argumento, de onde veio cada parte, a auditoria e a minha
> resposta. modelo oficial copiado em 02/12/2026; veja o [excelente](https://github.com/lsfcin/lsf-links/blob/main/ai4good/artefatos/artigo/excelente.md) e o [raso](https://github.com/lsfcin/lsf-links/blob/main/ai4good/artefatos/artigo/raso.md).

> [!note] Apoio assistido por IA (02/12/2026) — mapa a conferir pela autora
> Onde está a matéria-prima de cada marco nas folhas deste repositório. Não é texto do artigo nem decisão.
>
> | marco | sai de | estado em 02/12 |
> |:--|:--|:--|
> | 0 · veículo e modelo | [lista de veículos](https://github.com/lsfcin/lsf-links/blob/main/ai4good/artefatos/cmp/veiculos.md); template LNCS (BRACIS) já em `article/` | IHC e From Junior to Senior escolhidos em 02/12; falta o template SBC compilando no Overleaf |
> | 1 · introdução | `brw.md` § 1 (onde atacar), § 6 (refinamento) e § 7 (resumo); `cmp.md` § 6 (contribuição) | folhas prontas; frase de contribuição do cmp ainda sem versão autoral |
> | 2 · relacionados | `cmp.md` § 3 (10 artigos), § 4 (3 + 3) e § 5 (matriz de oito eixos) | folhas prontas |
> | 3 · método | `flx.md` § 1 (arquitetura); `tec.md` §§ 1–3; código publicado em [rayfrance/luzia](https://github.com/rayfrance/luzia) v0.5.1 | flx e tec descrevem o Gemini flash-lite com chave (versão `9727f6e`); a v0.5.1 usa o modelo da sessão do Claude Code |
> | 4 · desenho dos experimentos | `exp.md` (custo medido); `sem3.md` e `sem3-kit.md` (comparação planejada para 25/11); `docs/teste/ROTEIRO.md` e `AVALIACAO.md` no repositório da Luzia (teste de campo) | hipóteses e limiares nunca commitados; teste com pessoas não executado |
> | 5 · resultados | o teste executado + script de análise no repositório | sem dados |
> | 6 · submissão | o artigo inteiro | no fim |
>
> Opções de veículo para a decisão do passo 0 (todas da lista da disciplina; prazos e limites de página a conferir na página oficial de cada um):
> - **IHC** (Simpósio Brasileiro de Fatores Humanos em Sistemas Computacionais): IHC, próximo do tema (desenvolvedores usando agentes).
> - **SBIE** (Simpósio Brasileiro de Informática na Educação): foco em aprendizagem.
> - **BRACIS**: o template LNCS já está configurado em `article/`, mas o tema é menos de IA do que de IHC e educação.
> - **CHI**: onde saíram os dois artigos completos mais próximos (From Junior to Senior e Code with Me, CHI 2026), com formato mais longo.
>
> Candidatos a artigo base, entre os selecionados no `cmp.md` § 4: From Junior to Senior (CHI 2026, completo) e Code with Me (CHI 2026, completo). Vibe-GUIDE é preprint e não serve de base.

## passo 0 · veículo e modelo

**o veículo alvo:** IHC, Simpósio Brasileiro de Fatores Humanos em Sistemas Computacionais (conferência). Decisão da autora em 02/12/2026: “ihc mesmo”. [preencha: por que ele, nas suas palavras]

> [!note] Fatos da chamada oficial mais recente, conferidos em 02/12/2026 (assistido por IA)
> A chamada do IHC 2027 ainda não foi publicada; o que segue é da [chamada de artigos completos do IHC 2026](https://ihc.sbc.org.br/2026/index.php/en/full-papers/) e precisa ser revisto quando sair a de 2027.
> - Estrato CAPES A3 (2021–2024), segundo a própria chamada.
> - Três trilhas de artigo completo: Ideias Inovadoras e Resultados Emergentes, Pesquisa e Relatos de Experiência. A escolha da trilha está em aberto.
> - Português ou inglês; sugere 15 a 20 páginas, sem contar referências.
> - Template obrigatório: modelo acessível de uma coluna da SBC ([Overleaf](https://drive.google.com/file/d/1eHBKDv3TpT53j5xhTGcVCUUUUVutm2TC/view?usp=sharing)). O LNCS em `article/` não serve.
> - Revisão duplo-anônima: links do GitHub e afiliações anonimizados.
> - Seção obrigatória “Considerações Éticas” (Res. CNS 510/2016 para estudos com pessoas), medidas de LGPD e declaração do uso de IA generativa na escrita, sugerida em “Agradecimentos”.
> - Datas de 2026, só como referência: submissão em 28/05, apresentação de 19 a 23/10.

**o artigo base:** Dana Feng, Bhada Yun e April Yi Wang (2026). *From Junior to Senior: Allocating Agency and Navigating Professional Growth in Agentic AI-Mediated Software Engineering*. CHI 2026, artigo completo, 24 p. DOI: [10.1145/3772318.3791642](https://doi.org/10.1145/3772318.3791642) · [texto aberto](https://arxiv.org/html/2602.00496v2). Decisão da autora em 02/12/2026: “From Junior to Senior”. Metadados copiados do catálogo do `cmp.md` § 3; o bibtex ainda precisa ser pego no DOI. [preencha: por que é do mesmo tipo que o seu]

> [!note] Atenção ao usar o molde (assistido por IA)
> O guia pede para seguir o artigo base e o modelo do veículo. Do artigo base vêm a ordem das seções e o tom. O tamanho e o formato vêm do IHC: 15 a 20 páginas no template SBC de uma coluna, enquanto o artigo base tem 24 páginas no formato da ACM.

**o modelo compila:** [preencha: link do Overleaf, só leitura]

## marco 1 · introdução

**o argumento, sem IA:** [preencha: 4 tópicos, um por parágrafo]

1. **o problema e quem sofre:** [preencha: o número e a fonte, da crise do brw]
2. **o que se usa hoje e onde falha:** [preencha: as ferramentas do cmp]
3. **a proposta e o óbvio abandonado:** [preencha: a alavanca do brw]
4. **as contribuições:** [preencha: 1 ou 2, cada uma com o experimento que a sustenta]

**de onde veio cada frase:** [preencha: parágrafo → trecho da folha]

## marco 2 · trabalhos relacionados

| abordagem | os artigos | a diferença | a concessão |
|:--|:--|:--|:--|
| [preencha] | [preencha] | [preencha: onde a proposta avança] | [preencha: onde ela perde ou empata] |
| [preencha] | [preencha] | [preencha] | [preencha] |

**a ficha de cada artigo:** [preencha: artigo · o que propõe · como · resultado · limitação, os 10]

**a tabela comparativa:** [preencha: a matriz do cmp, como entra no artigo]

## marco 3 · método

**a figura:** [preencha: o fluxograma do flx, e o parágrafo que a percorre]

| componente | recebe | faz, com | produz | onde roda | custo, medido ou estimado |
|:--|:--|:--|:--|:--|:--|
| [preencha] | [preencha] | [preencha] | [preencha] | [preencha] | [preencha] |

**a técnica base:** [preencha: referência, e o que você mudou nela]

**reprodução:** [preencha: modelo e versão, onde estão os parâmetros, e um comando com entrada e saída]

## marco 4 · desenho dos experimentos

| hipótese | o número que a derruba | o commit, antes de 25/11 |
|:--|:--|:--|
| [preencha] | [preencha] | [preencha] |

**a receita:** [preencha: casos → condições → gabarito → métricas]

**dados:** [preencha: origem, tamanho, a separação entre ajuste e teste, e como a incerteza é reportada]

**linhas de base e ablação:** [preencha: o jeito de hoje, o competidor mais forte, e as peças retiradas]

**ética:** [preencha: consentimento, ou por que não há pessoas; e o que foi simulado]

**emendas:** [preencha: cada mudança depois do piloto, com data e motivo]

## marco 5 · resultados e discussão

| hipótese | resultado, com n e intervalo | veredito |
|:--|:--|:--|
| [preencha] | [preencha: o número, e o script que o produziu] | [preencha: sustentada, contrariada ou inconclusiva] |

**ablação e erros:** [preencha: exemplos reais dos dados, o que passou a funcionar e o que deixou de funcionar]

**a discussão:** observamos [preencha]; comparado a [preencha], isso sugere [preencha]; não permite concluir [preencha].

**limitações:** [preencha]

## marco 6 · pronto para submissão

**título:** [preencha: o problema e a abordagem]

**resumo, em cinco movimentos:** [preencha: problema → proposta → método → resultado com número → conclusão]

**a conclusão responde a:** [preencha: cada contribuição da introdução, e o que mudou nela depois dos resultados]

**referências conferidas:** [preencha: quantas, e onde cada bibtex foi pego]

**formato:** [preencha: páginas, modelo do veículo, anonimização]

## auditoria cega

**o veredito da conversa nova:** [preencha: a tabela, colada sem editar]

**a minha resposta, sem IA:** [preencha: uma linha por pendência]
