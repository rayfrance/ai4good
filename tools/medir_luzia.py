"""Mede o custo de um comando da Luzia (tempo de parede e pico de memória) numa cópia dos dados.

Usado para o slide de custo da banca (va2/banca.md). Roda o código do repositório da Luzia
(`--luzia`, padrão C:/Repositorio/luzia) com LUZIA_PRIVATE apontando para uma CÓPIA da pasta
privada, para não mexer nos dados reais. Acrescenta uma linha por execução em
outputs/banca/medicao-luzia.jsonl, só com números (sem conteúdo do pedido ou da resposta).

No modo agente (padrão desde a 0.5.0) o comando não chama o modelo: grava um pedido e
para. O tempo do modelo é medido à parte, do pedido gravado à resposta gravada
(`--modelo-de PEDIDO RESPOSTA`, pelas datas dos arquivos).

Uso:
  python tools/medir_luzia.py --privado COPIA --rotulo r1 triagem
  python tools/medir_luzia.py --privado COPIA --rotulo r1 responder ID --arquivo R --modelo M
  python tools/medir_luzia.py --rotulo r1 --modelo-de PEDIDO.json RESPOSTA.json
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

import psutil

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / 'outputs' / 'banca' / 'medicao-luzia.jsonl'


def versao(luzia: Path) -> str:
    sha = subprocess.run(['git', '-C', str(luzia), 'rev-parse', '--short', 'HEAD'],
                         capture_output=True, text=True).stdout.strip()
    sujo = subprocess.run(['git', '-C', str(luzia), 'status', '--porcelain', '--', 'luzia'],
                          capture_output=True, text=True).stdout.strip()
    return sha + ('-sujo' if sujo else '')


def medir_comando(luzia: Path, privado: str, cmd: list[str]) -> dict:
    env = dict(os.environ, LUZIA_PRIVATE=privado, PYTHONIOENCODING='utf-8')
    saida = Path(privado) / f'saida-{int(time.time())}.txt'
    t0 = time.perf_counter()
    with open(saida, 'w', encoding='utf-8') as f:
        p = subprocess.Popen([sys.executable, str(luzia / 'luzia' / 'lz.py'), 'cli', *cmd], env=env,
                             stdout=f, stderr=subprocess.STDOUT, cwd=str(luzia))
        proc, pico = psutil.Process(p.pid), 0
        while p.poll() is None:
            try:
                for q in [proc] + proc.children(recursive=True):
                    pico = max(pico, getattr(q.memory_info(), 'peak_wset', 0) or q.memory_info().rss)
            except psutil.Error:
                pass
            time.sleep(0.02)
    dt = time.perf_counter() - t0
    linhas = saida.read_text(encoding='utf-8').splitlines()
    pedido = next((ln.split('=', 1)[1] for ln in linhas if ln.startswith('LUZIA_AGENTE_PEDIDO=')), None)
    return {'comando': cmd[0], 'parede_s': round(dt, 2), 'pico_memoria_mib': round(pico / 2**20, 1),
            'codigo_saida': p.returncode, 'pediu_modelo': pedido is not None, 'pedido': pedido}


def main() -> int:
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser()
    ap.add_argument('--luzia', default='C:/Repositorio/luzia')
    ap.add_argument('--privado')
    ap.add_argument('--rotulo', required=True)
    ap.add_argument('--modelo-de', nargs=2, metavar=('PEDIDO', 'RESPOSTA'))
    ap.add_argument('cmd', nargs=argparse.REMAINDER)
    a = ap.parse_args()
    luzia = Path(a.luzia)
    reg = {'quando': datetime.now().isoformat(timespec='seconds'), 'rotulo': a.rotulo, 'versao_luzia': versao(luzia),
           'maquina': f'{os.cpu_count()} CPUs · {round(psutil.virtual_memory().total / 2**30)} GiB'}
    if a.modelo_de:
        ped, resp = (Path(x) for x in a.modelo_de)
        reg.update({'comando': 'modelo (subagente)', 'parede_s': round(resp.stat().st_mtime - ped.stat().st_mtime, 2)})
    else:
        reg.update(medir_comando(luzia, a.privado, a.cmd))
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(json.dumps({k: v for k, v in reg.items() if k != 'pedido'}, ensure_ascii=False) + '\n')
    print(json.dumps(reg, ensure_ascii=False, indent=1))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
