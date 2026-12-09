"""Cria uma cópia do perfil da Luzia sem dados da empresa, para a banca usar no notebook da autora.

Não muda o código da Luzia: a cópia é uma pasta de dados separada, usada com LUZIA_PRIVATE.

O que sai da cópia:
- entregas, commits e ligações entrega↔prisma (títulos, mensagens e áreas do repositório de trabalho);
- todas as análises da Luzia (as de prisma também citam entregas); o payload da última triagem
  (`estado_legado`); sessões e links do painel; pedidos ao modelo (pasta `agente/`);
- identidades do git; caminhos do repositório e do currículo em `entrada.json`; repositórios autorizados
  em `observer.json` (sem eles, a Luzia não volta a ler o repositório da empresa);
- `runs.jsonl`.

Depois, procura no que ficou os termos que só aparecem nos dados da empresa (palavras dos títulos de
entrega, das mensagens de commit e das áreas, o nome da pasta do repositório e o domínio do e-mail) e
mostra onde ainda aparecem. Nada é apagado nessa busca: ela só aponta o que revisar.

Uso:
  python tools/perfil_banca.py --origem ~/.luzia --destino ~/.luzia-banca
  python tools/perfil_banca.py --destino ~/.luzia-banca --so-verificar
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sqlite3
import sys
from pathlib import Path

APAGAR_TABELAS = ('entrega', 'commit_', 'entrega_prisma', 'acesso_sessao', 'acesso_link')
COMUNS = set("""
para com sem uma umas uns por pela pelo das dos nas nos que como mais entre sobre ajuste ajustes corrige corrigir
correcao correção adiciona adicionar remove remover atualiza atualizar cria criar novo nova teste testes test tests
fix feat docs chore refactor merge pull request branch main develop feature release hotfix src app lib bin obj
controller controllers service services model models view views repository repositories helper helpers util
utils config dto dtos api web site core data domain infra infrastructure application shared common base
index startup program shared scripts script sql json xml html css cshtml csproj sln js ts cs resx properties
migrations migration interfaces interface entities entity tela telas campo campos valor valores lista listagem
cadastro cadastros relatorio relatório relatorios consulta consultas filtro filtros botao botão erro erros
""".split())


def termos_da_empresa(db: sqlite3.Connection, entrada: dict) -> set[str]:
    textos = []
    for titulo, areas in db.execute('select titulo, areas_json from entrega'):
        textos += [str(titulo or ''), str(areas or '')]
    for mensagem, areas in db.execute('select mensagem, areas_json from commit_'):
        textos += [str(mensagem or ''), str(areas or '')]
    termos = set()
    for t in textos:
        for w in re.findall(r'[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ0-9]{3,}', t):
            if w.lower() not in COMUNS:
                termos.add(w.lower())
    repo = (entrada.get('repo') or '').replace('\\', '/').rstrip('/')
    if repo:
        termos.add(repo.split('/')[-1].lower())
    autor = entrada.get('author') or ''
    if '@' in autor:
        termos.add(autor.split('@', 1)[1].split('.')[0].lower())
    return {t for t in termos if len(t) >= 4}


def textos_restantes(db: sqlite3.Connection):
    """(tabela, coluna, id, texto) de tudo o que ainda tem texto livre."""
    consultas = {
        'avanco': ('id', ['titulo', 'conteudo_json', 'onde']),
        'avanco_evento': ('id', ['onde', 'resumo', 'motivo', 'extra_json']),
        'leitura': ('id', ['texto', 'base_json']),
        'perfil': ('chave', ['valor_json']),
        'trajetoria_versao': ('numero', ['foto_json']),
        'prisma': ('nome', ['palavras_json']),
        'sessao_evento': ('id', ['extensao', 'ferramenta']),
        'chamada_modelo': ('id', ['registro_json']),
    }
    for tabela, (chave, colunas) in consultas.items():
        for linha in db.execute(f'select {chave}, {", ".join(colunas)} from {tabela}'):
            for col, val in zip(colunas, linha[1:]):
                if val:
                    yield tabela, col, linha[0], str(val)


def verificar(destino: Path, termos: set[str]) -> dict:
    db = sqlite3.connect(destino / 'luzia.db')
    achados: dict[str, dict[str, int]] = {}
    for tabela, col, _id, texto in textos_restantes(db):
        baixo = texto.lower()
        for t in termos:
            if re.search(rf'(?<![a-z0-9]){re.escape(t)}(?![a-z0-9])', baixo):
                achados.setdefault(t, {}).setdefault(f'{tabela}.{col}', 0)
                achados[t][f'{tabela}.{col}'] += 1
    db.close()
    return achados


def main() -> int:
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser()
    ap.add_argument('--origem', type=Path)
    ap.add_argument('--destino', type=Path, required=True)
    ap.add_argument('--so-verificar', action='store_true')
    a = ap.parse_args()
    destino = a.destino.expanduser()
    termos_arq = destino / 'termos-empresa.json'  # fica só na pasta privada da banca, fora de qualquer git

    if not a.so_verificar:
        origem = a.origem.expanduser()
        if destino.exists():
            print(f'{destino} já existe: apague antes de criar de novo.', file=sys.stderr)
            return 1
        shutil.copytree(origem, destino, ignore=shutil.ignore_patterns('painel.json', 'agente', 'runs.jsonl', '.env',
                                                                       'saida-*.txt', '*.log'))
        entrada = json.loads((destino / 'entrada.json').read_text(encoding='utf-8'))
        db = sqlite3.connect(destino / 'luzia.db')
        termos = termos_da_empresa(db, entrada)
        with db:
            for t in APAGAR_TABELAS:
                db.execute(f'delete from {t}')
            # as análises de prisma também citam entregas na base: saem todas (o painel oferece gerar de novo)
            db.execute('delete from leitura')
            db.execute("update perfil set valor_json = '[]' where chave = 'identidades'")
            # payload e fontes da última triagem (texto do trabalho); a Luzia lê com `or {}`
            db.execute("update perfil set valor_json = '{}' where chave = 'estado_legado'")
            linha = db.execute("select valor_json from perfil where chave = 'entregas_desde'").fetchone()
            if linha and linha[0]:
                desde = json.loads(linha[0])
                for k in ('identidades', 'meus', 'titulos'):
                    if k in desde:
                        desde[k] = [] if isinstance(desde[k], list) else {}
                db.execute("update perfil set valor_json = ? where chave = 'entregas_desde'",
                           (json.dumps(desde, ensure_ascii=False),))
        db.execute('vacuum')
        db.close()
        for k in ('repo', 'author', 'cv_pdf'):
            entrada[k] = ''
        entrada['incluir_historico_ia'] = False
        (destino / 'entrada.json').write_text(json.dumps(entrada, ensure_ascii=False, indent=1), encoding='utf-8')
        obs = json.loads((destino / 'observer.json').read_text(encoding='utf-8'))
        obs['autorizados'] = []
        (destino / 'observer.json').write_text(json.dumps(obs, ensure_ascii=False, indent=1), encoding='utf-8')
        termos_arq.write_text(json.dumps(sorted(termos), ensure_ascii=False), encoding='utf-8')
        print(f'cópia criada em {destino}; {len(termos)} termos da empresa para conferir')

    termos = set(json.loads(termos_arq.read_text(encoding='utf-8')))
    achados = verificar(destino, termos)
    if not achados:
        print('nenhum termo da empresa encontrado no que ficou')
    for t, onde in sorted(achados.items()):
        print(f'{t}: ' + ', '.join(f'{k} ×{n}' for k, n in sorted(onde.items())))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
