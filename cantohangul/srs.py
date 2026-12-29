"""A tiny SM-2 spaced-repetition scheduler.

Designed for a capped daily session: learners see a finish line
(``due_today`` returns at most ``limit`` cards) instead of an endless
queue. Thirty focused minutes a day beats a guilty backlog.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta


@dataclass
class Card:
    front: str
    back: str
    ease: float = 2.5
    interval_days: int = 0
    repetitions: int = 0
    due: date = field(default_factory=date.today)

    def review(self, quality: int, today: date | None = None) -> "Card":
        """Grade recall 0 (blank) to 5 (perfect) and reschedule."""
        today = today or date.today()
        if quality < 3:
            self.repetitions = 0
            self.interval_days = 1
        else:
            if self.repetitions == 0:
                self.interval_days = 1
            elif self.repetitions == 1:
                self.interval_days = 6
            else:
                self.interval_days = round(self.interval_days * self.ease)
            self.repetitions += 1
        self.ease = max(
            1.3,
            self.ease + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02)),
        )
        self.due = today + timedelta(days=self.interval_days)
        return self


def due_today(cards: list[Card], limit: int = 20,
              today: date | None = None) -> list[Card]:
    """Cards due now, capped so a daily session always has an end."""
    today = today or date.today()
    due = [c for c in cards if c.due <= today]
    due.sort(key=lambda c: c.due)
    return due[:limit]
