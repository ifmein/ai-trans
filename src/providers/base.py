from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional


class TranslationProvider(ABC):
    @abstractmethod
    def translate_text(self, text: str, model: Optional[str] = None) -> str:
        """Translate the provided text and return translated output."""
        ...
