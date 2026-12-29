"""Hangul syllable decomposition and Korean pronunciation rules.

The rule engine covers the sound changes (음운 변화) that trip up
Cantonese-speaking beginners most: batchim neutralisation, liaison,
tensification, nasalisation, liquidisation, palatalisation, aspiration
and ㅎ-deletion. It is a teaching model, not a full phonological
transducer: every rule it applies is reported back with a plain-language
explanation so learners can see *why* a word sounds the way it does.
"""

from __future__ import annotations

INITIALS = list("ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ")
MEDIALS = list("ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ")
FINALS = [""] + list("ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ")

_SBASE = 0xAC00
_LCOUNT, _VCOUNT, _TCOUNT = 19, 21, 28

# Every final consonant is pronounced as one of seven sounds (칠종성).
NEUTRALISED = {
    "ㄱ": "ㄱ", "ㄲ": "ㄱ", "ㅋ": "ㄱ", "ㄳ": "ㄱ", "ㄺ": "ㄱ",
    "ㄴ": "ㄴ", "ㄵ": "ㄴ", "ㄶ": "ㄴ",
    "ㄷ": "ㄷ", "ㅅ": "ㄷ", "ㅆ": "ㄷ", "ㅈ": "ㄷ", "ㅊ": "ㄷ",
    "ㅌ": "ㄷ", "ㅎ": "ㄷ",
    "ㄹ": "ㄹ", "ㄼ": "ㄹ", "ㄽ": "ㄹ", "ㄾ": "ㄹ", "ㅀ": "ㄹ",
    "ㅁ": "ㅁ", "ㄻ": "ㅁ",
    "ㅂ": "ㅂ", "ㅍ": "ㅂ", "ㅄ": "ㅂ", "ㄿ": "ㅂ",
    "ㅇ": "ㅇ",
}

# Double finals split before a vowel: first half stays, second half moves.
DOUBLE_FINALS = {
    "ㄳ": ("ㄱ", "ㅅ"), "ㄵ": ("ㄴ", "ㅈ"), "ㄶ": ("ㄴ", "ㅎ"),
    "ㄺ": ("ㄹ", "ㄱ"), "ㄻ": ("ㄹ", "ㅁ"), "ㄼ": ("ㄹ", "ㅂ"),
    "ㄽ": ("ㄹ", "ㅅ"), "ㄾ": ("ㄹ", "ㅌ"), "ㄿ": ("ㄹ", "ㅍ"),
    "ㅀ": ("ㄹ", "ㅎ"), "ㅄ": ("ㅂ", "ㅅ"),
}

TENSE = {"ㄱ": "ㄲ", "ㄷ": "ㄸ", "ㅂ": "ㅃ", "ㅅ": "ㅆ", "ㅈ": "ㅉ"}
ASPIRATED = {"ㄱ": "ㅋ", "ㄷ": "ㅌ", "ㅂ": "ㅍ", "ㅈ": "ㅊ"}
NASALISED = {"ㄱ": "ㅇ", "ㄷ": "ㄴ", "ㅂ": "ㅁ"}

RULE_EXPLANATIONS = {
    "liaison": ("연음", "收音搬去下一個音節做聲母，好似廣東話連讀咁順過去。"),
    "neutralisation": ("받침 중화", "收音只會讀成七個音之一（ㄱ ㄴ ㄷ ㄹ ㅁ ㅂ ㅇ），寫法同讀法唔同。"),
    "tensification": ("경음화", "前面係 ㄱ/ㄷ/ㅂ 收音，後面個聲母會變緊音（된소리）。"),
    "nasalisation": ("비음화", "收音撞到 ㄴ/ㅁ 會鼻音化：ㄱ→ㅇ、ㄷ→ㄴ、ㅂ→ㅁ。"),
    "liquidisation": ("유음화", "ㄴ 同 ㄹ 相遇，兩個都變 ㄹ，讀起嚟滑好多。"),
    "palatalisation": ("구개음화", "ㄷ/ㅌ 收音撞到 ㅣ，會變 ㅈ/ㅊ。"),
    "aspiration": ("격음화", "ㅎ 同 ㄱ/ㄷ/ㅂ/ㅈ 合體，變送氣音 ㅋ/ㅌ/ㅍ/ㅊ。"),
    "h_deletion": ("ㅎ 탈락", "ㅎ 收音喺母音前面會消失，唔使讀出嚟。"),
}


def decompose(char: str) -> tuple[str, str, str] | None:
    """Split one Hangul syllable into (initial, medial, final) jamo."""
    code = ord(char) - _SBASE
    if not 0 <= code < _LCOUNT * _VCOUNT * _TCOUNT:
        return None
    initial = INITIALS[code // (_VCOUNT * _TCOUNT)]
    medial = MEDIALS[(code // _TCOUNT) % _VCOUNT]
    final = FINALS[code % _TCOUNT]
    return initial, medial, final


def compose(initial: str, medial: str, final: str = "") -> str:
    """Join jamo back into a Hangul syllable."""
    code = (
        _SBASE
        + INITIALS.index(initial) * _VCOUNT * _TCOUNT
        + MEDIALS.index(medial) * _TCOUNT
        + FINALS.index(final)
    )
    return chr(code)


def pronounce(word: str) -> tuple[str, list[str]]:
    """Return (pronounced spelling, rule keys applied) for a Korean word.

    >>> pronounce("한국어")[0]
    '한구거'
    >>> pronounce("학교")[0]
    '학꾜'
    >>> pronounce("같이")[0]
    '가치'
    """
    syllables: list[list[str]] = []
    for char in word:
        parts = decompose(char)
        if parts is None:
            syllables.append([char, "", ""])
        else:
            syllables.append([parts[0], parts[1], parts[2]])

    rules: list[str] = []

    def note(rule: str) -> None:
        if rule not in rules:
            rules.append(rule)

    for i in range(len(syllables) - 1):
        cur, nxt = syllables[i], syllables[i + 1]
        if not cur[1] or not nxt[1] or not cur[2]:
            continue
        final = cur[2]

        if nxt[0] == "ㅇ":  # next syllable starts with a vowel sound
            if final == "ㅇ":
                continue  # 강아지 keeps its ㅇ batchim
            if final == "ㅎ":
                cur[2] = ""
                note("h_deletion")
            elif final in DOUBLE_FINALS:
                stay, move = DOUBLE_FINALS[final]
                cur[2] = stay
                if move == "ㅎ":
                    note("h_deletion")
                else:
                    nxt[0] = move
                    note("liaison")
            elif final in ("ㄷ", "ㅌ") and nxt[1] == "ㅣ":
                nxt[0] = "ㅈ" if final == "ㄷ" else "ㅊ"
                cur[2] = ""
                note("palatalisation")
            else:
                nxt[0] = final
                cur[2] = ""
                note("liaison")
            continue

        # Next syllable starts with a consonant.
        neutral = NEUTRALISED.get(final, final)
        if final in ("ㅎ", "ㄶ", "ㅀ") and nxt[0] in ASPIRATED:
            cur[2] = "" if final == "ㅎ" else DOUBLE_FINALS[final][0]
            nxt[0] = ASPIRATED[nxt[0]]
            note("aspiration")
        elif nxt[0] in ("ㄴ", "ㅁ") and neutral in NASALISED:
            cur[2] = NASALISED[neutral]
            note("nasalisation")
        elif (final, nxt[0]) in (("ㄴ", "ㄹ"), ("ㄹ", "ㄴ")):
            cur[2], nxt[0] = "ㄹ", "ㄹ"
            note("liquidisation")
        elif neutral in ("ㄱ", "ㄷ", "ㅂ") and nxt[0] in TENSE:
            nxt[0] = TENSE[nxt[0]]
            note("tensification")

    out = []
    for initial, medial, final in syllables:
        if not medial:
            out.append(initial)
            continue
        if final and NEUTRALISED.get(final, final) != final:
            final = NEUTRALISED[final]
            note("neutralisation")
        out.append(compose(initial, medial, final))
    return "".join(out), rules


def explain(word: str) -> str:
    """Human-readable pronunciation breakdown, Cantonese-first."""
    spoken, rules = pronounce(word)
    lines = [f"{word} → [{spoken}]"]
    for rule in rules:
        korean, cantonese = RULE_EXPLANATIONS[rule]
        lines.append(f"  · {korean}：{cantonese}")
    if not rules:
        lines.append("  · 照字面讀就得，冇音變。")
    return "\n".join(lines)
