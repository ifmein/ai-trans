from __future__ import annotations

from .base import TranslationProvider
from .deepseek import DeepseekProvider


class ProviderNotFoundError(ValueError):
    pass


_PROVIDERS: dict[str, TranslationProvider] = {
    "deepseek": DeepseekProvider(),
}


def get_provider(name: str) -> TranslationProvider:
    provider = _PROVIDERS.get(name.lower())
    if provider is None:
        raise ProviderNotFoundError(f"Provider '{name}' is not supported. Available providers: {', '.join(_PROVIDERS)}")
    return provider


def available_providers() -> list[str]:
    return list(_PROVIDERS)
