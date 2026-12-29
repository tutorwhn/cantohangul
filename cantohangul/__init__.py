"""CantoHangul: Korean learning tools built for Cantonese speakers."""

from .hangul import decompose, compose, pronounce, explain
from .speech_levels import PHRASES, to_casual, to_polite
from .srs import Card, due_today

__version__ = "0.1.0"
__all__ = [
    "decompose", "compose", "pronounce", "explain",
    "PHRASES", "to_casual", "to_polite",
    "Card", "due_today",
]
