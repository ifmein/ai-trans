from __future__ import annotations

from typing import Optional

from .base import TranslationProvider


class DeepseekProvider(TranslationProvider):
    def translate_text(self, text: str, model: Optional[str] = None) -> str:
        """Stub deepseek provider. Replace this with a real API integration later."""
        model_text = f" (model={model})" if model else ""
        return f"[deepseek translation{model_text}]\n\n{text}"
