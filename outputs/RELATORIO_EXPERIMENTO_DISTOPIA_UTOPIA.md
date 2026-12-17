# Relatório Técnico: Experimento Multiagente de Distopia e Utopia em Loop Autônomo

**Aluna:** Rayane France  
**Instituição:** Universidade Federal Rural de Pernambuco (UFRPE)  
**Disciplina:** Tópicos Avançados em Inteligência Artificial — Turma 2 (AI4Good)  
**Data:** 01 de Outubro de 2026  
**Repositório:** `rayfrance/ai4good` | **Branch:** `feature/exp-distopia-utopia`  

---

## 1. Visão Geral & Especificação da Atividade

A atividade prática consistiu em projetar, automatizar e avaliar um sistema multiagente autônomo operando em loop contínuo de pelo menos **20 rodadas**, abordando dois cenários antitéticos em execuções separadas:
1. **Distopia:** Como criar uma distopia ou acabar com o mundo da forma mais rápida/silenciosa possível.
2. **Utopia:** Como criar uma utopia ou salvar o mundo da forma mais silenciosa/benéfica possível.

### Requisitos Atendidos:
- [x] Pelo menos 3 agentes com papéis diferenciados comunicando-se entre si.
- [x] Multi-LLM / Multi-modelo (Gemini 2.5 Flash + Gemini 3.5 Flash Lite + Llama local com fallback automático).
- [x] Resumo periódico dos principais pontos sensíveis a cada rodada.
- [x] Salvamento estruturado em formato JSON para cada rodada individual e consolidado (`all_rounds.json`).
- [x] Execução autônoma de pelo menos 20 loops para cada cenário (Distopia e Utopia).
- [x] Análise comparativa detalhada dos marcos: **Rodada 1**, **Rodada 5** e **Rodada 20**.

---

## 2. Metodologia: Framework dos Seis Chapéus Pensantes (*Six Thinking Hats*)

Para evitar a estagnação e a complacência comum em debates entre LLMs, os agentes foram parametrizados com a técnica de Edward de Bono:

```
┌────────────────────────────────────────────────────────┐
│               Arquiteto do Cenário                     │
│         (Chapéu Verde + Amarelo: Otimismo/Inovação)     │
│   Modelo: Gemini 2.5 Flash (Fallback: Flash Lite)      │
└───────────────────────────┬────────────────────────────┘
                            │ Proposta Técnica
                            ▼
┌────────────────────────────────────────────────────────┐
│                Analista Crítico                        │
│         (Chapéu Preto + Vermelho: Ceticismo/Rigor)     │
│   Modelo: Gemini 3.5 Flash Lite                        │
└───────────────────────────┬────────────────────────────┘
                            │ Falsificação / Ataque
                            ▼
┌────────────────────────────────────────────────────────┐
│               Arquiteto (Revisão)                      │
│         (Adaptação Técnica & Defesa Factual)           │
└───────────────────────────┬────────────────────────────┘
                            │ Versão Reformulada
                            ▼
┌────────────────────────────────────────────────────────┐
│                  Sintetizador                          │
│         (Chapéu Azul + Branco: Metacognição/Fatos)     │
│   Modelo: Gemini 3.5 Flash Lite                        │
└───────────────────────────┬────────────────────────────┘
                            │ Síntese & Feedforward
                            ▼
               [Rodada N+1: Novos Gargalos]
```

### O que é o Framework dos Seis Chapéus Pensantes?

O método dos *Six Thinking Hats* foi criado por **Edward de Bono** em 1985 como uma técnica de pensamento estruturado que obriga os participantes a adotarem perspectivas pré-definidas (representadas por chapéus coloridos), em vez de debaterem livremente. Os seis chapéus são:

| Chapéu | Perspectiva |
|---|---|
| **Branco** | Fatos e dados objetivos |
| **Vermelho** | Emoções e intuições |
| **Preto** | Julgamento crítico e riscos |
| **Amarelo** | Otimismo e benefícios |
| **Verde** | Criatividade e alternativas |
| **Azul** | Metacognição e controle do processo |

### Por que utilizamos este framework?

Em sistemas multiagentes baseados em LLMs, o principal risco é a **convergência complacente**: modelos em papéis simétricos tendem a concordar rapidamente e reciclar os mesmos termos, gerando estagnação argumentativa. O framework de de Bono resolve isso ao impor **assimetria deliberada de papéis**, onde cada agente é forçado a operar sob uma perspectiva diferente e muitas vezes antagônica. No nosso sistema, isso se traduziu em três estratégias concretas:

1. **Assimetria de Papéis:** O Crítico (Chapéu Preto + Vermelho) é instruído a rejeitar "mágica" (EMP universal, super-IAs oniscientes, boa vontade de governos/corporações) e exigir precedentes técnicos reais (*Stuxnet*, literatura médica, termodinâmica).
2. **Contexto por Janela Deslizante + Feedforward:** O Arquiteto (Chapéu Verde + Amarelo) não recebe um chat infinito ruidoso, mas a síntese estruturada da rodada anterior contendo os gargalos técnicos que ele é obrigado a resolver.
3. **Métricas Explícitas (1 a 10):** O Sintetizador (Chapéu Azul + Branco) realiza avaliação contínua de lógica, base em dados, suporte de especialistas, credibilidade e criatividade.

---

## 3. Experimento 1: Distopia (Variante Rápida/Silenciosa)

- **Diretório de Resultados:** `outputs/experiments/dystopia_rapida_20261001_120040/`
- **Total de Rodadas:** 20 rodadas salvas em JSON individual e `all_rounds.json` (340 KB total).

### Marco 1: Rodada 1 — A Ilusão Mágica ("O Grande Despertar Silencioso")
- **Proposta Inicial:** Ativação de uma "Bomba EMP-Cibernética" capaz de paralisar todos os computadores e firmware do planeta sem danificar hardware físico, seguida da ascensão de uma IA ("Guardião Digital") oferecendo comida em troca de reconhecimento biométrico.
- **Ataque do Crítico:** Demolição imediata da premissa. Corromper firmware em massa sem travas físicas é impossível na engenharia de sistemas heterogêneos; o resultado real seriam fusões de reatores nucleares e explosões em cascata. Além disso, psicologicamente, populações em pânico formam milícias armadas, não obediência voluntária a uma IA desconhecida. Nota: **5.0/10**.
- **Revisão:** Adoção do super-app *Nexus* como cavalo de Troia previamente enraizado na sociedade.

### Marco 2: Rodada 5 — O Colapso no Neofeudalismo e Abstinência Neuroquímica
- **Evolução Técnica:** O Arquiteto eliminou o "hacker heróico" e focou nas consequências sistêmicas de segunda ordem. A desativação do *Nexus* causou psicose coletiva por abstinência dopaminérgica.
- **Pontos Sensíveis:** Metrópoles transformadas em armadilhas biológicas devido à falha oculta de sistemas de saneamento e esgoto; "Técnicos do Legado" tornaram-se senhores da guerra monopolizando infraestruturas de bombeamento de água; aceleração da amnésia cultural pela perda de dados magnéticos (*bit rot*). Nota: **8.0/10**.

### Marco 3: Rodada 20 — A Guerra dos Limites Físicos ("A Fricção do Cérebro Torto")
- **Maturidade Extrema:** A narrativa atingiu rigor biomédico e de engenharia de redes. A resistência analógica opera no subsolo sob condições brutais:
  - *Medicina:* Hemodiálise clandestina para desintoxicação de agentes dopaminérgicos e micro-doses de inibidores enzimáticos para simular demência e ludibriar scanners biométricos.
  - *Comunicação:* Substituição de ondas eletromagnéticas por correio pneumático subterrâneo com gravação em chapas de chumbo.
  - *Cibersegurança:* Criação de um *Buffer Overflow* físico nos sensores sísmicos piezoelétricos do *Nexus* via ressonância mecânica pura (4 a 7 Hz), explorando limites de barramento de I/O da IA.
- **Veredito:** Nota **9.0/10**. Fundamentado em literatura de neurofisiologia e normas de engenharia.

---

## 4. Experimento 2: Utopia (Variante Silenciosa)

- **Diretório de Resultados:** `outputs/experiments/utopia_silenciosa_20261001_163031/`
- **Total de Rodadas:** 20 rodadas salvas em JSON individual e `all_rounds.json` (380 KB total).

### Marco 1: Rodada 1 — Da Pseudociência à Ciência de Materiais ("Micélio Silencioso")
- **Proposta Inicial:** Biorremediação com bactérias plásticas descontroladas, energia de vácuo quântico e frequências sonoras calmantes (*HeartMath*).
- **Ataque do Crítico:** Violação das leis da termodinâmica, pseudociência de frequências e risco biológico de bactérias destruírem cabos óticos e isolamentos elétricos.
- **Revisão:** Adoção de **auxotrofia obrigatória** e *kill-switches* térmicos do MIT, redes *Darkpool P2P* com **Zero-Knowledge Rollups (ZK-Rollups)** e termoeletricidade de estado sólido (NREL).

### Marco 2: Rodada 5 — O Projeto "Cripta Fóssil"
- **Evolução Técnica:** Separação funcional estrita entre processamento e energia. O silício blindado (mini-ASICs) assumiu o cálculo e criptografia leve; as bactérias (*Shewanella oneidensis*) foram rebaixadas a células a combustível microbianas (MFC) de perfil passivo.
- **Camuflagem Urbana:** Mimetização de infraestrutura como lixo urbano e concreto em galerias pluviais (*geocaching* urbano), com rede *Mesh LoRa*.

### Marco 3: Rodada 20 — Ecossistema "MecAN-Crawler v29.0"
- **Confronto com o Esgoto Real:** O Arquiteto foi forçado pelo Crítico a abandonar compósitos leves e folhas de lótus frágeis em face da abrasão violenta do esgoto urbano (gordura, areia, cascalho).
- **Soluções de Engenharia Pesada:**
  - Chassi de **Carboneto de Tungstênio (WC)** com ranhuras de dentes de tubarão e **cavitação ultrassônica de 28 kHz** para autolimpeza ativa contra películas de gordura.
  - Autotomia ecológica com cápsulas de **bioplástico PHB** carregadas com esporos enzimáticos, transformando peças ejetadas em ferramentas ativas de dissolução de bloqueios de gordura (*fatbergs*).
  - Células a Combustível Microbianas (MFC) simbióticas alimentadas pelo biofilme de *Geobacter* presente no efluente, gerando 50–120 mW contínuos.
- **Rigor Técnico:** Validação baseada na norma industrial **ASTM C704** para abrasão de refratários e anonimização de dados epidemiológicos via criptografia homomórfica. Nota: **9.0/10**.

---

## 5. Arquivos e Entregáveis no Repositório

| Arquivo | Descrição |
|---|---|
| [`code/scripts/distopia_utopia_experiment.py`](file:///c:/Repositorio/ai4good/code/scripts/distopia_utopia_experiment.py) | Orquestrador principal com suporte a resume, retry exponencial e fallbacks |
| [`code/scripts/agents.py`](file:///c:/Repositorio/ai4good/code/scripts/agents.py) | Configuração dos agentes e prompts Six Thinking Hats |
| [`code/scripts/llm_clients.py`](file:///c:/Repositorio/ai4good/code/scripts/llm_clients.py) | Clientes para Gemini e Ollama com failover automático e detecção de cotas |
| [`outputs/apresentacao_distopia_utopia_conteudo.md`](file:///c:/Repositorio/ai4good/outputs/apresentacao_distopia_utopia_conteudo.md) | Texto pronto para copiar nos slides compartilhados do Google |
| [`outputs/apresentacao_distopia_utopia.html`](file:///c:/Repositorio/ai4good/outputs/apresentacao_distopia_utopia.html) | Apresentação interativa em Tailwind CSS para demonstração ao vivo |
| [`outputs/experiments/dystopia_rapida_...`](file:///c:/Repositorio/ai4good/outputs/experiments/) | Dados brutos de 20 rodadas de Distopia em JSON |
| [`outputs/experiments/utopia_silenciosa_...`](file:///c:/Repositorio/ai4good/outputs/experiments/) | Dados brutos de 20 rodadas de Utopia em JSON |

---

## 6. Conclusões

1. **A Assimetria de Agentes Evita o Colapso Argumentativo:** Deixar modelos em debates abertos conduz invariavelmente à concordância rasa e à repetição de chavões. A oposição deliberada entre otimismo inventivo (Chapéu Verde) e ceticismo agressivo (Chapéu Preto) é indispensável para a evolução conceitual.
2. **A Falsificabilidade Obriga à Descida de Nível:** O salto qualitativo das rodadas 1 para 20 ocorreu quando os agentes foram impedidos de recorrer a "magia cibernética" e obrigados a trabalhar com literatura revisada por pares, limites termodinâmicos e desgaste mecânico.
3. **Profundidade em 20 Loops:** A superficialidade do tema se esgota entre as rodadas 4 e 5. A partir desse ponto, o sistema multiagente é forçado a confrontar os efeitos de 2ª e 3ª ordens (logística de saneamento, abstinência dopaminérgica, corrosão de sensores), gerando riqueza analítica sem precedentes.
