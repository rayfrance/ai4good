"""
Clientes de modelos de linguagem da arena: Gemini (remoto) e Ollama (local).

Cada chamada devolve um `LLMResult` com o texto, o resumo do raciocínio
(quando o modelo pensa), a latência e a contagem de tokens. Esses números
alimentam as métricas operacionais do relatório (latência, custo, tokens).
"""

from __future__ import annotations

import logging
import os
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)

# Carrega o .env da raiz do repositório (dois níveis acima de code/arena/).
try:
    from dotenv import load_dotenv

    load_dotenv(Path(__file__).resolve().parents[2] / ".env")
except ImportError:
    logger.warning("python-dotenv não encontrado; o .env não foi carregado.")


@dataclass
class LLMResult:
    """Resultado de uma chamada a um modelo."""

    text: str
    model: str
    thoughts: str = ""  # resumo do raciocínio (thinking), se houver
    latency_s: float = 0.0
    tokens_in: Optional[int] = None
    tokens_out: Optional[int] = None
    tokens_thinking: Optional[int] = None
    extra: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return asdict(self)


class BaseLLMClient(ABC):
    """Interface comum aos provedores."""

    def __init__(self, model_name: str):
        self._model_name = model_name

    @property
    def model_name(self) -> str:
        return self._model_name

    @abstractmethod
    def generate(
        self,
        prompt: str,
        system_prompt: str = "",
        temperature: float = 0.7,
        max_output_tokens: int = 2048,
        thinking: bool = False,
        thinking_budget: int = 1024,
    ) -> LLMResult:
        """Gera uma resposta. `thinking` liga a cadeia de raciocínio do modelo."""


class GeminiClient(BaseLLMClient):
    """Cliente da API Gemini, com troca automática de modelo em 429/503."""

    def __init__(
        self,
        model_name: str = "gemini-3.5-flash-lite",
        api_key: Optional[str] = None,
        fallback_models: Optional[list[str]] = None,
    ):
        super().__init__(model_name)
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY")
        self.fallback_models = fallback_models or []
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY não encontrada no ambiente nem no .env.")
        try:
            from google import genai
        except ImportError as e:
            raise ImportError("Instale google-genai para usar o GeminiClient.") from e
        self.client = genai.Client(api_key=self.api_key, http_options={"timeout": 90000})
        self.types = genai.types

    def _config(self, system_prompt, temperature, max_output_tokens, thinking, thinking_budget):
        kwargs = {"temperature": temperature, "max_output_tokens": max_output_tokens}
        if system_prompt:
            kwargs["system_instruction"] = system_prompt
        if thinking:
            # include_thoughts devolve um resumo do raciocínio, gravado no JSON da rodada.
            kwargs["thinking_config"] = self.types.ThinkingConfig(
                thinking_budget=thinking_budget, include_thoughts=True
            )
        return self.types.GenerateContentConfig(**kwargs)

    def generate(
        self,
        prompt: str,
        system_prompt: str = "",
        temperature: float = 0.7,
        max_output_tokens: int = 2048,
        thinking: bool = False,
        thinking_budget: int = 1024,
    ) -> LLMResult:
        models = [self.model_name] + [m for m in self.fallback_models if m != self.model_name]
        config = self._config(system_prompt, temperature, max_output_tokens, thinking, thinking_budget)
        last_error: Exception | None = None

        for model in models:
            for attempt in range(1, 4):
                t0 = time.perf_counter()
                try:
                    resp = self.client.models.generate_content(
                        model=model, contents=prompt, config=config
                    )
                    latency = time.perf_counter() - t0
                    parts = resp.candidates[0].content.parts or []
                    thoughts = "\n".join(p.text for p in parts if getattr(p, "thought", False) and p.text)
                    text = "\n".join(p.text for p in parts if not getattr(p, "thought", False) and p.text)
                    usage = resp.usage_metadata
                    return LLMResult(
                        text=text,
                        model=model,
                        thoughts=thoughts,
                        latency_s=round(latency, 2),
                        tokens_in=getattr(usage, "prompt_token_count", None),
                        tokens_out=getattr(usage, "candidates_token_count", None),
                        tokens_thinking=getattr(usage, "thoughts_token_count", None),
                    )
                except Exception as e:  # noqa: BLE001 - registramos e tentamos de novo
                    last_error = e
                    msg = str(e)
                    if "PerDay" in msg or "limit: 0" in msg:
                        logger.warning("Cota diária esgotada em %s; trocando de modelo.", model)
                        break
                    transient = any(k in msg for k in ("503", "429", "UNAVAILABLE", "RESOURCE_EXHAUSTED"))
                    logger.warning("Tentativa %d/3 em %s falhou: %s", attempt, model, msg[:200])
                    if not transient:
                        break
                    time.sleep(attempt * 5)
        raise RuntimeError(f"Todos os modelos Gemini falharam ({models}): {last_error}")


class OllamaClient(BaseLLMClient):
    """Cliente do servidor local Ollama (SLM rodando na máquina)."""

    def __init__(self, model_name: str = "qwen2.5:1.5b", num_ctx: int = 8192):
        super().__init__(model_name)
        self.endpoint = os.environ.get("OLLAMA_URL", "http://localhost:11434") + "/api/generate"
        self.num_ctx = num_ctx

    def generate(
        self,
        prompt: str,
        system_prompt: str = "",
        temperature: float = 0.7,
        max_output_tokens: int = 2048,
        thinking: bool = False,
        thinking_budget: int = 1024,
    ) -> LLMResult:
        import requests

        payload = {
            "model": self.model_name,
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_predict": max_output_tokens,
                "temperature": temperature,
                "num_ctx": self.num_ctx,
            },
        }
        if system_prompt:
            payload["system"] = system_prompt
        if thinking:
            # Só modelos com raciocínio (ex.: qwen3, deepseek-r1) aceitam "think".
            payload["think"] = True

        t0 = time.perf_counter()
        try:
            resp = requests.post(self.endpoint, json=payload, timeout=900)
            resp.raise_for_status()
        except requests.exceptions.ConnectionError as e:
            raise ConnectionError(
                "Ollama indisponível em localhost:11434. Rode 'ollama serve'."
            ) from e
        data = resp.json()
        return LLMResult(
            text=data.get("response", ""),
            model=self.model_name,
            thoughts=data.get("thinking", "") or "",
            latency_s=round(time.perf_counter() - t0, 2),
            tokens_in=data.get("prompt_eval_count"),
            tokens_out=data.get("eval_count"),
        )


class DryRunClient(BaseLLMClient):
    """Cliente simulado para testar o fluxo sem chamar APIs."""

    def generate(self, prompt, system_prompt="", temperature=0.7, max_output_tokens=2048,
                 thinking=False, thinking_budget=1024) -> LLMResult:
        text = f"[DRY RUN] resposta simulada ({len(prompt)} caracteres de prompt)."
        if "consultas de busca" in prompt:
            text = "impacto da IA no emprego 2025\nconsumo de energia de data centers IEA"
        return LLMResult(text=text, model=f"dry-run:{self.model_name}",
                         thoughts="[DRY RUN] raciocínio simulado" if thinking else "")


def get_client(provider: str, model_name: str = "", fallback_models: Optional[list[str]] = None) -> BaseLLMClient:
    """Fábrica de clientes: 'gemini', 'ollama' ou 'dry'."""
    provider = provider.lower().strip()
    if provider == "gemini":
        return GeminiClient(model_name or "gemini-3.5-flash-lite", fallback_models=fallback_models)
    if provider == "ollama":
        return OllamaClient(model_name or "qwen2.5:1.5b")
    if provider == "dry":
        return DryRunClient(model_name or "dry")
    raise ValueError(f"Provedor desconhecido: '{provider}'. Use 'gemini', 'ollama' ou 'dry'.")
