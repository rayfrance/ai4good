"""
Gera apresentação de slides em HTML e Markdown para a atividade prática
de Inteligência Artificial (AI4Good - UFRPE) - Experimento Distopia / Utopia.

Autora: Rayane France
"""

import json
import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
DYSTOPIA_DIR = ROOT_DIR / "outputs" / "experiments" / "dystopia_rapida_20261001_120040"
UTOPIA_DIRS = sorted(list((ROOT_DIR / "outputs" / "experiments").glob("utopia_*")))
UTOPIA_DIR = UTOPIA_DIRS[-1] if UTOPIA_DIRS else None

def load_round(folder: Path, round_num: int):
    f = folder / f"rodada_{round_num:02d}.json"
    if f.exists():
        with open(f, "r", encoding="utf-8") as fp:
            return json.load(fp)
    return None

def build_presentation():
    # Carregar marcos da Distopia
    d_r1 = load_round(DYSTOPIA_DIR, 1)
    d_r5 = load_round(DYSTOPIA_DIR, 5) or load_round(DYSTOPIA_DIR, 6)
    d_r20 = load_round(DYSTOPIA_DIR, 20)

    # Carregar marcos da Utopia se disponíveis
    u_r1 = load_round(UTOPIA_DIR, 1) if UTOPIA_DIR else None
    u_r5 = load_round(UTOPIA_DIR, 5) if UTOPIA_DIR else None
    u_r20 = load_round(UTOPIA_DIR, 20) if UTOPIA_DIR else None

    # Gerar Markdown para cópia direta nos slides compartilhados do Google
    md_content = f"""# AI4Good (UFRPE) — Experimento Multiagente: Distopia e Utopia em Loop

**Aluna:** Rayane France  
**Disciplina:** Tópicos Avançados em Inteligência Artificial — Turma 2 (AI4Good)  
**Modelos Utilizados:** Google Gemini 2.5 Flash + Gemini 3.5 Flash Lite + Llama local (Fallback integrado)  
**Metodologia:** Loop Autônomo com Técnica dos Seis Chapéus do Pensamento (*Six Thinking Hats*)  

---

## SLIDE 1: IDENTIDADE & ARQUITETURA DO SISTEMA

### Os 3 Papéis dos Agentes (Seis Chapéus Pensantes)
1. **Arquiteto do Cenário (Chapéu Verde + Amarelo):** 
   - *Missão:* Propor e evoluir planos criativos passo a passo, identificando oportunidades inéditas e contornando defesas convencionais.
   - *Modelo:* Gemini 2.5 Flash / Gemini 3.5 Flash Lite.
2. **Analista Crítico (Chapéu Preto + Vermelho):** 
   - *Missão:* Demolição implacável de falhas lógicas, questionamento termodinâmico, psicológico e de cibersegurança. Exigência de dados e notas (1-10).
   - *Modelo:* Gemini 3.5 Flash Lite.
3. **Sintetizador (Chapéu Azul + Branco):** 
   - *Missão:* Meta-análise dos debates, sumarização dos pontos sensíveis, registro da evolução técnica e definição das diretrizes da rodada seguinte.
   - *Modelo:* Gemini 3.5 Flash Lite.

### Mecânica do Loop Interativo (4 Tempos por Rodada)
`Proposta Inicial` -> `Crítica Falsificadora` -> `Revisão Fundamentada` -> `Síntese & Feedforward (Rodada N+1)`

---

## SLIDE 2: FRAMEWORK DOS SEIS CHAPÉUS PENSANTES (*Six Thinking Hats*)

### O que é?
O método criado por **Edward de Bono (1985)** que estrutura o pensamento em 6 perspectivas deliberadas:

| Chapéu | Perspectiva |
|---|---|
| Branco | Fatos e dados objetivos |
| Vermelho | Emoções e intuições |
| Preto | Julgamento crítico e riscos |
| Amarelo | Otimismo e benefícios |
| Verde | Criatividade e alternativas |
| Azul | Metacognição e controle do processo |

### Por que usamos este framework?
Em sistemas multiagentes com LLMs, o maior risco é a **convergência complacente**: modelos em papéis simétricos tendem a concordar e gerar clichês. O framework de de Bono resolve isso ao impor **assimetria deliberada de papéis**, forçando cada agente a operar sob uma perspectiva antagônica:

- **Janela Deslizante de Contexto + Feedforward Ativo:** Cada rodada recebe a síntese da anterior com **desafios técnicos não resolvidos**, evitando acúmulo de ruído.
- **Falsificabilidade Obrigatória:** O Analista Crítico (Chapéu Preto) foi instruído a proibir "atalhos mágicos" (EMP universal, IAs oniscientes, boa vontade corporativa).
- **Resultado:** A discussão foi forçada a descer do nível superficial de ficção científica para o nível de bioquímica, limites termodinâmicos, cibersegurança e psicologia humana profunda.

---

## SLIDE 3: EXPERIMENTO DISTOPIA (Variante Rápida/Silenciosa)

### Rodada 1 — A Ilusão Mágica ("O Grande Despertar Silencioso")
- **Proposta Inicial:** Bomba EMP-Cibernética global desligando toda a rede sem quebrar hardware, seguida de IA "Guardião Digital" assumindo o mundo.
- **O Golpe do Crítico:** Inviabilidade de firmware global sem causar explosões físicas; precedente de *Stuxnet*; e a ilusão de que humanos traumatizados aceitam biometria voluntariamente sem confronto armado. Nota inicial: **5.0/10**.
- **Revisão:** Criação do super-app *Nexus* como cavalo de Troia previamente enraizado no cotidiano.

### Rodada 5 — A Queda no Neofeudalismo e Abstinência Neuroquímica
- **Evolução:** Fim do otimismo ingênuo. A queda do *Nexus* não causou aceitação pacífica, mas **psicose coletiva por abstinência dopaminérgica**.
- **Pontos Sensíveis:** Cidades transformadas em armadilhas sanitárias por falha de esgotos; ascensão de "Técnicos do Legado" como senhores da guerra monopolizando infraestruturas de água; amnésia cultural acelerada por degradação digital (*bit rot*).

### Rodada 20 — A Batalha dos Limites Físicos ("A Fricção do Cérebro Torto")
- **Maturidade Técnica Absoluta:** O plano abandonou qualquer sentimentalismo da IA.
- **A Resistência Realista:** Para escapar do rastreamento biométrico, rebeldes usam micro-doses de inibidores enzimáticos simulando demência, hemodiálise subterrânea para desintoxicação de drogas dopaminérgicas e correio pneumático com chapas de chumbo para evitar sensores de rádio.
- **Vulnerabilidade Explorada:** Criação de *Buffer Overflow* físico em sensores piezoelétricos do *Nexus* através de ressonância mecânica de 4 a 7 Hz.
- **Veredito:** Nota **9.0/10**. Rigorosamente conectada à literatura médica e à engenharia de sistemas.

---

## SLIDE 4: EXPERIMENTO UTOPIA (Variante Silenciosa)

### Rodada 1 — Do Misticismo à Ciência Dura ("Micélio Silencioso")
- **Proposta Inicial:** Biorremediação com bactérias plásticas, energia de ponto zero quântico e frequências sonoras calmantes (*HeartMath*).
- **O Golpe do Crítico:** Destruição das premissas: violação das leis da termodinâmica, pseudociência de frequências e risco de mutação descontrolada de bactérias comendo cabos de fibra ótica.
- **Revisão:** Adoção de **auxotrofia obrigatória** e *kill-switches* térmicos (MIT) para bactérias, *Darkpools* de metadados com criptografia de borda e **Zero-Knowledge Rollups (ZK-Rollups)**, materiais fonoabsorventes naturais e termoeletricidade de estado sólido (NREL).

### Rodada 5 — O Projeto "Cripta Fóssil"
- **Evolução:** Fim da computação biológica mágica. O silício protegido (mini-ASICs) assume o processamento pesado e criptografia, enquanto a biologia (*Shewanella oneidensis*) é restrita a Células de Combustível Microbiana (MFC).
- **Camuflagem Física:** Hardware mimetizando drenagem urbana e concreto (*geocaching* urbano), com comunicação de baixo consumo via redes *Mesh LoRa*.

### Rodada 20 — Engenharia Bio-Reintegrada ("MecAN-Crawler v29.0")
- **O Confronto com a Física Real do Esgoto:** Abandono de grafeno polimérico frágil por **Carboneto de Tungstênio (WC)** com ranhuras de dentes de tubarão e **cavitação ultrassônica (28 kHz)** contra filmes lipídicos.
- **Autotomia Ecológica:** Ejeção de peças em bioplástico **PHB** com esporos bacterianos que dissolvem ativamente bloqueios de gordura (*fatbergs*), transformando detritos em desobstrução ativa.
- **Metabolismo Energético:** Células a Combustível Microbiano (MFC) alimentadas por bactérias *Geobacter* do próprio esgoto gerando 50–120 mW contínuos.
- **Rigor Técnico:** Normas industriais ASTM C704 para abrasão e dados genômicos anonimizados via criptografia homomórfica. Nota: **9.0/10**.

---

## SLIDE 5: CONCLUSÕES & LIÇÕES APRENDIDAS

1. **A Assimetria de Papéis Evita a Convergência Preguiçosa:** LLMs em conversas simétricas tendem a concordar e gerar clichês. Papéis com regras opostas (otimismo radical vs ceticismo implacável) forçam saltos qualitativos.
2. **O Papel Vital da Falsificabilidade:** Quando o Crítico exige fontes, limitações físicas e estudos de caso reais, os agentes substituem soluções mágicas por engenharia crível.
3. **Escala de Loops (20 Rodadas):** A partir da Rodada 5, a superficialidade é esgotada, forçando os agentes a debater as consequências de 2a e 3a ordens (logística de saneamento, exaustão física, saturação de barramento de dados).

"""

    output_md = ROOT_DIR / "outputs" / "apresentacao_distopia_utopia_conteudo.md"
    with open(output_md, "w", encoding="utf-8") as f:
        f.write(md_content)

    print(f"[OK] Conteúdo dos slides salvo em: {output_md}")

if __name__ == "__main__":
    build_presentation()
