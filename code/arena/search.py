"""
Busca na web em tempo de execução para os agentes da arena.

Usa o metabuscador DuckDuckGo (biblioteca `ddgs`), que não exige chave de API
e funciona igual para o modelo local (Ollama) e para o remoto (Gemini).

Protocolo (ver README): o agente com `search=True` primeiro escreve até N
consultas; a arena executa cada consulta aqui; os resultados entram no prompt
do agente como evidências numeradas [W1], [W2]..., que ele deve citar pela URL.
"""

from __future__ import annotations

import logging
import time
from dataclasses import dataclass, asdict

logger = logging.getLogger(__name__)


@dataclass
class SearchHit:
    query: str
    title: str
    url: str
    snippet: str

    def to_dict(self) -> dict:
        return asdict(self)


def web_search(query: str, max_results: int = 4, region: str = "wt-wt") -> list[SearchHit]:
    """Executa uma consulta e devolve os primeiros resultados (título, URL, trecho)."""
    try:
        from ddgs import DDGS
    except ImportError as e:
        raise ImportError("Instale a busca com: pip install ddgs") from e

    for attempt in range(1, 4):
        try:
            raw = DDGS(timeout=15).text(query, max_results=max_results, region=region) or []
            return [
                SearchHit(query=query, title=r.get("title", ""), url=r.get("href", ""), snippet=r.get("body", ""))
                for r in raw
            ]
        except Exception as e:  # noqa: BLE001 - a busca não pode derrubar a rodada
            logger.warning("Busca '%s' falhou (tentativa %d/3): %s", query, attempt, e)
            time.sleep(2 * attempt)
    return []


def parse_queries(text: str, max_queries: int) -> list[str]:
    """Extrai as consultas (uma por linha) da resposta do agente."""
    queries = []
    for line in text.splitlines():
        q = line.strip().lstrip("-*0123456789.) ").strip().strip('"').strip()
        if 3 <= len(q) <= 150:
            queries.append(q)
    return queries[:max_queries]


def format_evidence(hits: list[SearchHit], snippet_chars: int = 300) -> str:
    """Formata os resultados como bloco de evidências numeradas para o prompt."""
    if not hits:
        return "Evidências da web: a busca não retornou resultados nesta rodada."
    lines = ["Evidências da web (busca feita agora, em tempo de execução):"]
    for i, h in enumerate(hits, 1):
        lines.append(f"[W{i}] {h.title} — {h.url}\n     {h.snippet[:snippet_chars]}")
    lines.append(
        "Use estas evidências quando forem pertinentes e cite a URL. "
        "Não invente fontes: se algo não estiver nas evidências, diga que não foi verificado."
    )
    return "\n".join(lines)
