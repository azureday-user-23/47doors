"""Simple rule-based intent classifier for Lab 01."""

from dataclasses import dataclass
from enum import Enum
from typing import Any


class Intent(str, Enum):
    GREETING = "greeting"
    HELP = "help"
    TICKET = "ticket"
    KNOWLEDGE = "knowledge"
    FAREWELL = "farewell"
    UNKNOWN = "unknown"


@dataclass
class ClassificationResult:
    intent: Intent
    confidence: float


class IntentClassifier:
    """Classify user text into one of six intents."""

    def classify(self, text: Any) -> ClassificationResult:
        if text is None:
            return ClassificationResult(Intent.UNKNOWN, 0.1)

        if not isinstance(text, str):
            text = str(text)

        normalized = text.strip().lower()
        if not normalized:
            return ClassificationResult(Intent.UNKNOWN, 0.1)

        # Greeting intent
        if self._contains_any(
            normalized, ["hello", "hi", "good morning", "good afternoon", "hey"]
        ):
            return ClassificationResult(Intent.GREETING, 0.95)

        # Farewell intent
        if self._contains_any(
            normalized, ["goodbye", "bye", "thanks, bye", "thank you", "that's all"]
        ):
            return ClassificationResult(Intent.FAREWELL, 0.95)

        # Ticket intent
        if self._contains_any(
            normalized,
            [
                "ticket",
                "tkt-",
                "status of my ticket",
                "submit a support ticket",
                "check ticket",
            ],
        ):
            return ClassificationResult(Intent.TICKET, 0.95)

        # Knowledge intent
        if self._contains_any(
            normalized,
            [
                "how do i",
                "what are",
                "where is",
                "password",
                "library hours",
                "registrar office",
            ],
        ):
            return ClassificationResult(Intent.KNOWLEDGE, 0.9)

        # Help intent
        if self._contains_any(
            normalized,
            [
                "i need help",
                "assist me",
                "having trouble",
                "help with my account",
                "can you help",
            ],
        ):
            return ClassificationResult(Intent.HELP, 0.9)

        # Handle obviously noisy inputs as unknown.
        if (
            len(normalized) <= 2
            or normalized.isdigit()
            or normalized.isalpha()
            and len(normalized) > 8
            and " " not in normalized
        ):
            return ClassificationResult(Intent.UNKNOWN, 0.2)

        return ClassificationResult(Intent.UNKNOWN, 0.4)

    @staticmethod
    def _contains_any(text: str, candidates: list[str]) -> bool:
        return any(candidate in text for candidate in candidates)
