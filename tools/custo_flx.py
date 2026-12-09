"""Custo mensal da Luzia se fosse paga por API (va2/flx.md, § 2), sem arredondar nas parcelas.

Tokens: estimados em va2/flx.md (triagem pelo tamanho dos pedidos do piloto de 07/12, caracteres ÷ 4; acender com
pedido medido e resposta suposta; conversa sem medida). Preços por milhão de tokens consultados em 07/12/2026 em
https://platform.claude.com/docs/en/about-claude/pricing; dólar PTAX de venda de 07/12/2026 (Banco Central).
Escala: 1 pessoa, 22 dias úteis, 1 triagem por mês, 2 centelhas acesas e 2 conversões por dia.

Uso:  python tools/custo_flx.py
"""

PTAX = 5.6706
PRECOS = {'Opus 5.5': (4.0, 20.0), 'Sonnet 5.5': (2.0, 10.0)}   # US$ por milhão: entrada, saída
USOS = [  # nome, tokens de entrada, tokens de saída, vezes por mês
    ('triagem (2 pedidos)', 10_100, 4_900, 1),
    ('acender', 1_800, 750, 44),
    ('conversa de conversão', 20_000, 2_000, 44),
]


def main() -> None:
    for modelo, (p_in, p_out) in PRECOS.items():
        total = 0.0
        for nome, t_in, t_out, vezes in USOS:
            uso = (t_in * p_in + t_out * p_out) / 1e6 * PTAX
            total += uso * vezes
            print(f'{modelo:10} | {nome:22} | R$ {uso:.4f} por uso × {vezes:2} = R$ {uso * vezes:.2f}')
        print(f'{modelo:10} | total por mês          | R$ {total:.2f}\n')


if __name__ == '__main__':
    main()
