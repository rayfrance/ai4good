# arquitetura · Luzia v0.5.1

> diagrama pedido pelo [flx](flx.md), item 1. Versão: [rayfrance/luzia](https://github.com/rayfrance/luzia) `7f8e0fd` (0.5.1). Cor de cada passo: **IA** (modelo da sessão), **regra** (código da Luzia, sem modelo), **pessoa**. A tabela com entradas, saídas e custos está no [flx.md](flx.md).

> [!note] Montado pela IA (Claude Code, 07/12/2026) a partir do código da v0.5.1, a pedido da autora.

```mermaid
flowchart TB
    classDef ia fill:#e8defc,stroke:#7c5cc4,color:#1d1530
    classDef regra fill:#e3f1e6,stroke:#3f8a52,color:#10261a
    classDef pessoa fill:#fde7d6,stroke:#d0701f,color:#2c1606
    classDef dado fill:#f3f3f3,stroke:#888,color:#222

    subgraph MAQ["notebook da pessoa (tudo local, fora o modelo)"]
        direction TB
        P1["1 · pessoa: /luzia:triagem<br/>declara nível, meta e prazo"]:::pessoa
        R1["2 · regra: lê fontes autorizadas<br/>currículo, GitHub, commits (sem código),<br/>histórico das IAs (só com o sim)"]:::regra
        R2["3 · regra: monta o pedido<br/>(mascara se o interruptor estiver ligado)<br/>grava em private/agente/"]:::regra
        R3["5 · regra: valida o JSON, grava<br/>prismas, centelhas e plano no luzia.db"]:::regra
        H["6 · regra: hooks do Claude Code<br/>(SessionStart, UserPromptSubmit, PostToolUse)<br/>reconhecem palavras dos prismas"]:::regra
        P2["7 · pessoa: /luzia:acender PRISMA<br/>ou aceita uma centelha da sessão"]:::pessoa
        P3["9 · pessoa: responde à conversão<br/>com as próprias palavras"]:::pessoa
        R4["11 · regra: registrar + confirmar<br/>só com o sim da pessoa vira luz própria"]:::regra
        PAINEL["12 · regra: painel 127.0.0.1:8501<br/>login herdado do agente"]:::regra
        DOS["13 · regra: /luzia:dossie<br/>evidências para o líder ou o PDI"]:::regra
        DB[("private/luzia.db<br/>SQLite local")]:::dado
    end

    subgraph SESSAO["modelo da sessão do Claude Code (nuvem da Anthropic)"]
        M1["4 · IA: triagem<br/>onde está, aonde quer chegar,<br/>skills e plano em JSON"]:::ia
        M2["8 · IA: 3 centelhas novas<br/>do prisma pedido"]:::ia
        M3["10 · IA: conduz a conversão<br/>uma pergunta por vez, nota 0–4"]:::ia
    end

    P1 --> R1 --> R2 --> M1 --> R3 --> DB
    H --> DB
    P2 --> M2 --> R3
    DB --> M3
    M3 <--> P3
    M3 --> R4 --> DB
    DB --> PAINEL
    DB --> DOS
```

**Onde roda cada peça, e por quê**
- **No notebook:** tudo o que é regra (leitura das fontes, banco, hooks, painel, dossiê). Os dados de carreira ficam com a pessoa; ela decide o que manda ao líder.
- **Na nuvem, pelo modelo da sessão:** só os passos 4, 8 e 10. Desde a 0.5.0 a Luzia não tem chave de API: o pedido vai ao mesmo modelo que a pessoa já usa no Claude Code.
- **O que não sai da máquina:** código-fonte (dos commits vão só mensagem, data, extensões e linhas), o banco, o painel e o dossiê.
