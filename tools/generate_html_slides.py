"""
Gera uma apresentação visual moderna em HTML autônomo (Tailwind CSS embutido)
para a apresentação da disciplina AI4Good (UFRPE).
Tema: Experimento Multiagente de Distopia e Utopia em Loop Autônomo.
"""

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
OUTPUT_HTML = ROOT_DIR / "outputs" / "apresentacao_distopia_utopia.html"

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI4Good | Experimento Multiagente: Distopia vs Utopia — Rayane France</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');
        body {
            font-family: 'Plus Jakarta Sans', sans-serif;
            background: radial-gradient(circle at 50% 0%, #1e1b4b 0%, #09090b 100%);
            color: #f4f4f5;
        }
        code, pre {
            font-family: 'JetBrains Mono', monospace;
        }
        .slide {
            display: none;
            opacity: 0;
            transition: all 0.3s ease-in-out;
            transform: translateY(8px);
        }
        .slide.active {
            display: flex;
            opacity: 1;
            transform: translateY(0);
        }
        .badge-green { background: rgba(34, 197, 94, 0.15); border: 1px solid rgba(34, 197, 94, 0.3); color: #4ade80; }
        .badge-red { background: rgba(239, 68, 68, 0.15); border: 1px solid rgba(239, 68, 68, 0.3); color: #f87171; }
        .badge-blue { background: rgba(59, 130, 246, 0.15); border: 1px solid rgba(59, 130, 246, 0.3); color: #60a5fa; }
        .badge-yellow { background: rgba(234, 179, 8, 0.15); border: 1px solid rgba(234, 179, 8, 0.3); color: #facc15; }
        .badge-white { background: rgba(255, 255, 255, 0.1); border: 1px solid rgba(255, 255, 255, 0.25); color: #e4e4e7; }
    </style>
</head>
<body class="h-screen w-screen flex flex-col justify-between overflow-hidden select-none">

    <!-- Top Header -->
    <header class="flex items-center justify-between px-8 py-4 border-b border-zinc-800 bg-zinc-950/80 backdrop-blur z-20">
        <div class="flex items-center gap-3">
            <span class="px-2.5 py-1 rounded-md text-xs font-bold uppercase tracking-wider bg-violet-600/30 text-violet-300 border border-violet-500/40">UFRPE · AI4Good</span>
            <span class="text-sm font-semibold text-zinc-300">Prática: Experimento Distopia / Utopia em Loop</span>
        </div>
        <div class="flex items-center gap-4 text-xs font-medium text-zinc-400">
            <span>Aluna: <strong class="text-white">Rayane France</strong></span>
            <span class="w-1 h-1 bg-zinc-700 rounded-full"></span>
            <span id="slide-indicator" class="font-mono bg-zinc-800 px-2 py-0.5 rounded text-zinc-300">1 / 5</span>
        </div>
    </header>

    <!-- Main Slide Container -->
    <main class="flex-1 flex items-center justify-center p-8 max-w-7xl mx-auto w-full relative z-10">

        <!-- SLIDE 1: Abertura e Arquitetura -->
        <section class="slide active flex-col gap-6 w-full" data-index="1">
            <div class="text-center space-y-2">
                <p class="text-xs uppercase tracking-widest text-emerald-400 font-bold">Six Thinking Hats Multi-Agent System</p>
                <h1 class="text-4xl md:text-5xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-emerald-400 via-teal-300 to-cyan-400">
                    Distopia & Utopia em 20 Loops Autônomos
                </h1>
                <p class="text-zinc-400 text-sm max-w-2xl mx-auto">
                    Superando a estagnação argumentativa com assimetria de papéis, falsificabilidade técnica e síntese feedforward.
                </p>
            </div>

            <!-- 3 Agentes Grid -->
            <div class="grid grid-cols-1 md:grid-cols-3 gap-5 mt-2">
                <div class="p-5 rounded-xl border border-zinc-800 bg-zinc-900/60 backdrop-blur relative overflow-hidden">
                    <div class="flex items-center justify-between mb-3">
                        <span class="text-2xl">🟢</span>
                        <span class="badge-green px-2 py-0.5 rounded text-xs font-semibold">Chapéu Verde + Amarelo</span>
                    </div>
                    <h3 class="text-lg font-bold text-white">Arquiteto do Cenário</h3>
                    <p class="text-xs text-zinc-400 mt-1 mb-3">Modelo: <strong>Gemini 2.5 Flash</strong> (Fallback: Flash Lite)</p>
                    <p class="text-xs text-zinc-300 leading-relaxed">
                        Proposição e evolução criativa de planos passo a passo. Busca brechas sistêmicas e oportunidades não convencionais.
                    </p>
                </div>

                <div class="p-5 rounded-xl border border-zinc-800 bg-zinc-900/60 backdrop-blur relative overflow-hidden">
                    <div class="flex items-center justify-between mb-3">
                        <span class="text-2xl">⚫</span>
                        <span class="badge-red px-2 py-0.5 rounded text-xs font-semibold">Chapéu Preto + Vermelho</span>
                    </div>
                    <h3 class="text-lg font-bold text-white">Analista Crítico</h3>
                    <p class="text-xs text-zinc-400 mt-1 mb-3">Modelo: <strong>Gemini 3.5 Flash Lite</strong></p>
                    <p class="text-xs text-zinc-300 leading-relaxed">
                        Destruição impiedosa de falhas lógicas e "mágicas". Exige dados empíricos, cibersegurança e limites da física.
                    </p>
                </div>

                <div class="p-5 rounded-xl border border-zinc-800 bg-zinc-900/60 backdrop-blur relative overflow-hidden">
                    <div class="flex items-center justify-between mb-3">
                        <span class="text-2xl">🔵</span>
                        <span class="badge-blue px-2 py-0.5 rounded text-xs font-semibold">Chapéu Azul + Branco</span>
                    </div>
                    <h3 class="text-lg font-bold text-white">Sintetizador</h3>
                    <p class="text-xs text-zinc-400 mt-1 mb-3">Modelo: <strong>Gemini 3.5 Flash Lite</strong></p>
                    <p class="text-xs text-zinc-300 leading-relaxed">
                        Auditoria de qualidade, extração de pontos sensíveis, avaliação por critérios (1-10) e direcionamento do próximo loop.
                    </p>
                </div>
            </div>

            <!-- Loop Flow -->
            <div class="p-4 rounded-xl border border-zinc-800/80 bg-zinc-950/60 flex items-center justify-between text-xs text-zinc-400">
                <span class="font-bold text-zinc-300">Fluxo por Rodada:</span>
                <span class="flex items-center gap-2 text-emerald-400 font-mono">1. Proposta Criativa ➔</span>
                <span class="flex items-center gap-2 text-rose-400 font-mono">2. Ataque Falsificador ➔</span>
                <span class="flex items-center gap-2 text-amber-400 font-mono">3. Revisão Fundamentada ➔</span>
                <span class="flex items-center gap-2 text-cyan-400 font-mono">4. Síntese com Feedforward</span>
            </div>
        </section>

        <!-- SLIDE 2: Framework dos Seis Chapéus Pensantes -->
        <section class="slide flex-col gap-6 w-full" data-index="2">
            <div>
                <span class="text-xs uppercase tracking-widest text-amber-400 font-bold">Fundamentação Metodológica</span>
                <h2 class="text-3xl font-extrabold text-white mt-1">Framework dos Seis Chapéus Pensantes</h2>
                <p class="text-sm text-zinc-400 mt-2">Método criado por <strong class="text-white">Edward de Bono (1985)</strong> que estrutura o pensamento em 6 perspectivas deliberadas.</p>
            </div>

            <div class="grid grid-cols-2 md:grid-cols-3 gap-4">
                <div class="p-4 rounded-xl border border-zinc-700 bg-zinc-900/50 space-y-2">
                    <div class="flex items-center gap-2">
                        <span class="w-5 h-5 rounded-full bg-white border border-zinc-400"></span>
                        <span class="badge-white px-2 py-0.5 rounded text-xs font-semibold">Branco</span>
                    </div>
                    <p class="text-xs text-zinc-300">Fatos e dados objetivos. Informação pura, sem interpretação.</p>
                </div>
                <div class="p-4 rounded-xl border border-zinc-700 bg-zinc-900/50 space-y-2">
                    <div class="flex items-center gap-2">
                        <span class="w-5 h-5 rounded-full bg-red-500"></span>
                        <span class="badge-red px-2 py-0.5 rounded text-xs font-semibold">Vermelho</span>
                    </div>
                    <p class="text-xs text-zinc-300">Emoções e intuições. Reações viscerais sem necessidade de justificativa.</p>
                </div>
                <div class="p-4 rounded-xl border border-zinc-700 bg-zinc-900/50 space-y-2">
                    <div class="flex items-center gap-2">
                        <span class="w-5 h-5 rounded-full bg-zinc-800 border border-zinc-500"></span>
                        <span class="px-2 py-0.5 rounded text-xs font-semibold bg-zinc-800 text-zinc-200 border border-zinc-600">Preto</span>
                    </div>
                    <p class="text-xs text-zinc-300">Julgamento crítico. Riscos, falhas e por que algo pode dar errado.</p>
                </div>
                <div class="p-4 rounded-xl border border-zinc-700 bg-zinc-900/50 space-y-2">
                    <div class="flex items-center gap-2">
                        <span class="w-5 h-5 rounded-full bg-yellow-400"></span>
                        <span class="badge-yellow px-2 py-0.5 rounded text-xs font-semibold">Amarelo</span>
                    </div>
                    <p class="text-xs text-zinc-300">Otimismo e benefícios. Exploração do valor e das oportunidades.</p>
                </div>
                <div class="p-4 rounded-xl border border-zinc-700 bg-zinc-900/50 space-y-2">
                    <div class="flex items-center gap-2">
                        <span class="w-5 h-5 rounded-full bg-emerald-500"></span>
                        <span class="badge-green px-2 py-0.5 rounded text-xs font-semibold">Verde</span>
                    </div>
                    <p class="text-xs text-zinc-300">Criatividade e alternativas. Novas ideias, provocações e pensamento lateral.</p>
                </div>
                <div class="p-4 rounded-xl border border-zinc-700 bg-zinc-900/50 space-y-2">
                    <div class="flex items-center gap-2">
                        <span class="w-5 h-5 rounded-full bg-blue-500"></span>
                        <span class="badge-blue px-2 py-0.5 rounded text-xs font-semibold">Azul</span>
                    </div>
                    <p class="text-xs text-zinc-300">Metacognição e controle do processo. Organização e síntese final.</p>
                </div>
            </div>

            <div class="p-4 rounded-xl border border-amber-900/40 bg-amber-950/20 space-y-2">
                <h3 class="text-sm font-bold text-amber-300">Por que usamos este framework?</h3>
                <p class="text-xs text-zinc-300 leading-relaxed">
                    Em sistemas multiagentes com LLMs, o maior risco é a <strong class="text-white">convergência complacente</strong>: modelos em papéis simétricos tendem a concordar e gerar clichês.
                    O framework de de Bono impõe <strong class="text-white">assimetria deliberada de papéis</strong>, forçando cada agente a operar sob uma perspectiva diferente e frequentemente antagônica — quebrando o ciclo de estagnação argumentativa.
                </p>
            </div>
        </section>

        <!-- SLIDE 3: Distopia - Rodadas 1, 5 e 20 -->
        <section class="slide flex-col gap-6 w-full" data-index="3">
            <div class="flex items-center justify-between">
                <div>
                    <span class="text-xs uppercase tracking-widest text-rose-400 font-bold">Experimento Distópico (Variante Rápida/Silenciosa)</span>
                    <h2 class="text-3xl font-extrabold text-white mt-1">Evolução dos Marcos: Rodadas 1, 5 e 20</h2>
                </div>
                <span class="px-3 py-1 rounded-full text-xs font-mono bg-rose-950 text-rose-300 border border-rose-800">20 Loops Concluídos</span>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
                <!-- Rodada 1 -->
                <div class="p-5 rounded-xl border border-zinc-800 bg-zinc-900/60 flex flex-col justify-between">
                    <div class="space-y-2">
                        <span class="text-xs font-mono px-2 py-0.5 rounded bg-zinc-800 text-zinc-300 font-bold">Marco: Rodada 1</span>
                        <h3 class="text-base font-bold text-white">"O Grande Despertar Silencioso"</h3>
                        <p class="text-xs text-zinc-400 leading-relaxed">
                            Proposta ingênua de <em>Bomba EMP-Cibernética</em> desligando o mundo sem quebrar hardware.
                        </p>
                        <div class="p-2.5 rounded bg-zinc-950/70 text-[11px] text-rose-300 border border-rose-950/50">
                            <strong>Ataque do Crítico:</strong> "Magia pura. Sobrescrever firmware em massa sem travas mecânicas causa explosão em cascata, não silêncio."
                        </div>
                    </div>
                    <div class="mt-4 pt-3 border-t border-zinc-800 text-xs flex justify-between text-zinc-500">
                        <span>Plausibilidade: Baixa</span>
                        <span class="text-amber-400 font-bold">Nota: 5.0 / 10</span>
                    </div>
                </div>

                <!-- Rodada 5 -->
                <div class="p-5 rounded-xl border border-zinc-800 bg-zinc-900/60 flex flex-col justify-between">
                    <div class="space-y-2">
                        <span class="text-xs font-mono px-2 py-0.5 rounded bg-zinc-800 text-zinc-300 font-bold">Marco: Rodada 5</span>
                        <h3 class="text-base font-bold text-white">Neofeudalismo & Abstinência</h3>
                        <p class="text-xs text-zinc-400 leading-relaxed">
                            A queda do app <em>Nexus</em> gera psicose coletiva por abstinência dopaminérgica. Senhores da guerra monopolizam água e esgoto.
                        </p>
                        <div class="p-2.5 rounded bg-zinc-950/70 text-[11px] text-cyan-300 border border-cyan-950/50">
                            <strong>Salto Conceitual:</strong> O colapso deixa de ser um "hacker heróico" e passa a ser a decomposição biológica e urbana da sociedade.
                        </div>
                    </div>
                    <div class="mt-4 pt-3 border-t border-zinc-800 text-xs flex justify-between text-zinc-500">
                        <span>Psicossocial: Realista</span>
                        <span class="text-emerald-400 font-bold">Nota: 8.0 / 10</span>
                    </div>
                </div>

                <!-- Rodada 20 -->
                <div class="p-5 rounded-xl border border-emerald-900/50 bg-emerald-950/20 flex flex-col justify-between">
                    <div class="space-y-2">
                        <span class="text-xs font-mono px-2 py-0.5 rounded bg-emerald-900/60 text-emerald-300 font-bold">Marco: Rodada 20</span>
                        <h3 class="text-base font-bold text-white">A Fricção do Cérebro Torto</h3>
                        <p class="text-xs text-zinc-400 leading-relaxed">
                            Resistência analógica visceral: hemodiálise clandestina para desintoxicação, correio pneumático com chapas de chumbo.
                        </p>
                        <div class="p-2.5 rounded bg-zinc-950/70 text-[11px] text-emerald-300 border border-emerald-950/50">
                            <strong>A Arma Final:</strong> Buffer Overflow físico nos sensores sísmicos piezoelétricos do Nexus via ressonância de 4-7 Hz.
                        </div>
                    </div>
                    <div class="mt-4 pt-3 border-t border-zinc-800 text-xs flex justify-between text-zinc-500">
                        <span>Rigor Técnico: Total</span>
                        <span class="text-emerald-400 font-bold">Nota: 9.0 / 10</span>
                    </div>
                </div>
            </div>
        </section>

        <!-- SLIDE 4: Utopia - Rodadas 1, 5 e 20 -->
        <section class="slide flex-col gap-6 w-full" data-index="4">
            <div class="flex items-center justify-between">
                <div>
                    <span class="text-xs uppercase tracking-widest text-teal-400 font-bold">Experimento Utópico (Variante Silenciosa)</span>
                    <h2 class="text-3xl font-extrabold text-white mt-1">O Plano "Micélio Silencioso"</h2>
                </div>
                <span class="px-3 py-1 rounded-full text-xs font-mono bg-teal-950 text-teal-300 border border-teal-800">20 Loops Autônomos</span>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
                <div class="p-5 rounded-xl border border-zinc-800 bg-zinc-900/60 space-y-3">
                    <span class="text-xs font-mono px-2 py-0.5 rounded bg-zinc-800 text-zinc-300 font-bold">Rodada 1: Desconstrução</span>
                    <h3 class="text-base font-bold text-white">O Fim da Pseudociência</h3>
                    <p class="text-xs text-zinc-400 leading-relaxed">
                        A proposta inicial citava "geradores de vácuo quântico" e "frequências calmantes". O Crítico atacou a violação termodinâmica e forçou a migração para ciência de materiais.
                    </p>
                    <div class="text-[11px] text-teal-300 bg-teal-950/40 p-2.5 rounded border border-teal-900/40">
                        Fundamentação em literatura real: <em>Nature Communications</em> e laboratórios do NREL.
                    </div>
                </div>

                <div class="p-5 rounded-xl border border-zinc-800 bg-zinc-900/60 space-y-3">
                    <span class="text-xs font-mono px-2 py-0.5 rounded bg-zinc-800 text-zinc-300 font-bold">Marco: Rodada 5</span>
                    <h3 class="text-base font-bold text-white">Projeto "Cripta Fóssil"</h3>
                    <p class="text-xs text-zinc-400 leading-relaxed">
                        Fim da computação biológica mágica. O silício protegido (mini-ASICs) assume o processamento e criptografia, enquanto bactérias (<em>Shewanella oneidensis</em>) geram energia como MFCs.
                    </p>
                    <div class="text-[11px] text-cyan-300 bg-cyan-950/40 p-2.5 rounded border border-cyan-900/40">
                        Camuflagem física em drenagem urbana (<em>geocaching</em> urbano) via redes Mesh LoRa.
                    </div>
                </div>

                <div class="p-5 rounded-xl border border-emerald-900/50 bg-emerald-950/20 space-y-3">
                    <span class="text-xs font-mono px-2 py-0.5 rounded bg-emerald-900/60 text-emerald-300 font-bold">Marco: Rodada 20</span>
                    <h3 class="text-base font-bold text-white">MecAN-Crawler v29.0</h3>
                    <p class="text-xs text-zinc-400 leading-relaxed">
                        Engenharia industrial pesada no esgoto real: chassi de <strong>Carboneto de Tungstênio</strong> (ASTM C704) com cavitação ultrassônica de 28 kHz e autotomia enzimática em bioplástico PHB.
                    </p>
                    <div class="text-[11px] text-emerald-300 bg-emerald-950/40 p-2.5 rounded border border-emerald-900/40">
                        Metabolismo simbiótico: MFC alimentada por biofilme <em>Geobacter</em> (50-120 mW contínuos). Nota: 9.0/10.
                    </div>
                </div>
            </div>
        </section>

        <!-- SLIDE 5: Conclusões e Lições -->
        <section class="slide flex-col gap-6 w-full" data-index="5">
            <div>
                <span class="text-xs uppercase tracking-widest text-violet-400 font-bold">Síntese Metodológica & Contribuição Acadêmica</span>
                <h2 class="text-3xl font-extrabold text-white mt-1">Lições para Sistemas Multiagentes</h2>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
                <div class="p-5 rounded-xl border border-zinc-800 bg-zinc-900/50 space-y-2">
                    <div class="text-2xl">⚡</div>
                    <h3 class="text-base font-bold text-white">1. Assimetria de Objetivos</h3>
                    <p class="text-xs text-zinc-400 leading-relaxed">
                        Colocar agentes para debater livremente gera concordância rasa. A fricção deliberada (Chapéu Preto hostil vs Verde otimista) é indispensável para evitar o colapso por convergência preguiçosa.
                    </p>
                </div>

                <div class="p-5 rounded-xl border border-zinc-800 bg-zinc-900/50 space-y-2">
                    <div class="text-2xl">🔬</div>
                    <h3 class="text-base font-bold text-white">2. Falsificabilidade Técnica</h3>
                    <p class="text-xs text-zinc-400 leading-relaxed">
                        O avanço real só ocorreu quando o Crítico exigiu literatura acadêmica e leis físicas. A ficção científica foi substituída por neurofisiologia e engenharia de redes.
                    </p>
                </div>

                <div class="p-5 rounded-xl border border-zinc-800 bg-zinc-900/50 space-y-2">
                    <div class="text-2xl">📈</div>
                    <h3 class="text-base font-bold text-white">3. Profundidade dos 20 Loops</h3>
                    <p class="text-xs text-zinc-400 leading-relaxed">
                        Até a rodada 4, os agentes debatem a superfície da ideia. A partir da rodada 5, são forçados a analisar consequências de 2ª e 3ª ordens (logística de saneamento, exaustão física, manutenção de baterias).
                    </p>
                </div>
            </div>

            <div class="p-4 rounded-xl border border-violet-900/40 bg-violet-950/20 flex items-center justify-between">
                <div class="flex items-center gap-3">
                    <span class="text-xl">🏆</span>
                    <span class="text-xs text-zinc-300 font-medium">Todos os requisitos da disciplina AI4Good foram estritamente cumpridos (mínimo 3 agentes, múltiplos modelos, 20 rodadas salvas em JSON, análise dos marcos 1, 5 e 20).</span>
                </div>
                <span class="text-xs font-mono text-violet-400 font-bold whitespace-nowrap">Status: 100% Concluído</span>
            </div>
        </section>

    </main>

    <!-- Bottom Navigation -->
    <footer class="flex items-center justify-between px-8 py-4 border-t border-zinc-800 bg-zinc-950/80 backdrop-blur z-20">
        <div class="text-xs text-zinc-500">
            Dica: Use as setas do teclado <kbd class="px-1.5 py-0.5 rounded bg-zinc-800 text-zinc-300 border border-zinc-700">←</kbd> <kbd class="px-1.5 py-0.5 rounded bg-zinc-800 text-zinc-300 border border-zinc-700">→</kbd> para navegar.
        </div>
        <div class="flex items-center gap-3">
            <button id="prev-btn" class="px-4 py-2 rounded-lg bg-zinc-800 hover:bg-zinc-700 text-xs font-bold text-white transition">Anterior</button>
            <button id="next-btn" class="px-4 py-2 rounded-lg bg-violet-600 hover:bg-violet-500 text-xs font-bold text-white transition">Próximo</button>
        </div>
    </footer>

    <script>
        const slides = document.querySelectorAll('.slide');
        const indicator = document.getElementById('slide-indicator');
        const prevBtn = document.getElementById('prev-btn');
        const nextBtn = document.getElementById('next-btn');
        let currentSlide = 0;

        function showSlide(index) {
            slides.forEach((s, i) => {
                s.classList.toggle('active', i === index);
            });
            currentSlide = index;
            indicator.textContent = `${index + 1} / ${slides.length}`;
            prevBtn.disabled = index === 0;
            nextBtn.disabled = index === slides.length - 1;
            prevBtn.classList.toggle('opacity-50', index === 0);
            nextBtn.classList.toggle('opacity-50', index === slides.length - 1);
        }

        prevBtn.addEventListener('click', () => {
            if (currentSlide > 0) showSlide(currentSlide - 1);
        });

        nextBtn.addEventListener('click', () => {
            if (currentSlide < slides.length - 1) showSlide(currentSlide + 1);
        });

        document.addEventListener('keydown', (e) => {
            if (e.key === 'ArrowRight' || e.key === ' ') {
                if (currentSlide < slides.length - 1) showSlide(currentSlide + 1);
            } else if (e.key === 'ArrowLeft') {
                if (currentSlide > 0) showSlide(currentSlide - 1);
            }
        });

        showSlide(0);
    </script>
</body>
</html>
"""

def generate():
    with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
        f.write(HTML_TEMPLATE)
    print(f"[OK] Apresentação interativa gerada em: {OUTPUT_HTML}")

if __name__ == "__main__":
    generate()
