"""해요체 (polite) <-> 반말 (casual) conversion for everyday phrases.

Korean politeness is not decoration: using 반말 with a stranger or an
elder is rude, and using 해요체 with a close friend can feel distant.
Cantonese has no direct equivalent, so learners need both tracks from
day one. This module handles the common patterns and a starter phrase
table; irregulars live in the table, not in fake rules.
"""

from __future__ import annotations

# (polite 해요체, casual 반말, Cantonese meaning)
PHRASES: list[tuple[str, str, str]] = [
    ("안녕하세요", "안녕", "你好"),
    ("감사합니다", "고마워", "多謝"),
    ("죄송합니다", "미안해", "唔好意思／對唔住"),
    ("맛있어요", "맛있어", "好食"),
    ("괜찮아요", "괜찮아", "冇事／唔緊要"),
    ("알겠어요", "알겠어", "明白"),
    ("모르겠어요", "모르겠어", "唔知"),
    ("좋아요", "좋아", "好／鍾意"),
    ("싫어요", "싫어", "唔鍾意"),
    ("배고파요", "배고파", "肚餓"),
    ("피곤해요", "피곤해", "攰"),
    ("행복해요", "행복해", "開心／幸福"),
    ("축하해요", "축하해", "恭喜"),
    ("조심하세요", "조심해", "小心"),
    ("잘 자요", "잘 자", "早唞"),
    ("또 봐요", "또 봐", "再見／下次見"),
    ("얼마예요", "얼마야", "幾錢"),
    ("어디예요", "어디야", "喺邊"),
    ("뭐예요", "뭐야", "咩嚟㗎"),
    ("진짜예요", "진짜야", "真㗎"),
]

_TO_CASUAL = {polite: casual for polite, casual, _ in PHRASES}
_TO_POLITE = {casual: polite for polite, casual, _ in PHRASES}


def to_casual(polite: str) -> str:
    """Convert a polite phrase to 반말 where a known pattern applies."""
    if polite in _TO_CASUAL:
        return _TO_CASUAL[polite]
    if polite.endswith("예요"):
        return polite[:-2] + "야"
    if polite.endswith("이에요"):
        return polite[:-3] + "이야"
    if polite.endswith("요"):
        return polite[:-1]
    return polite


def to_polite(casual: str) -> str:
    """Convert a casual phrase to 해요체 where a known pattern applies."""
    if casual in _TO_POLITE:
        return _TO_POLITE[casual]
    if casual.endswith("야"):
        return casual[:-1] + "예요"
    if casual and not casual.endswith("요"):
        return casual + "요"
    return casual
