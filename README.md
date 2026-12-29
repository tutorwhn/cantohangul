# CantoHangul 🇭🇰🇰🇷

**廣東話人學韓文，唔使經英文。**
Korean learning tools built for Cantonese speakers — not translated for them.

Most Korean resources assume you think in English or Mandarin. Cantonese
speakers don't. We hear Korean batchim (收音) through a language that also
has checked finals (-p, -t, -k), we have no native equivalent of Korean
speech levels, and the sound changes that make spoken Korean differ from
written Korean are usually taught as a footnote. CantoHangul starts from
those three facts.

## What's here

### 1. A pronunciation rule engine that explains itself

Feed it a word; it shows how the word is actually pronounced and *which*
sound change （音變） caused it, explained in Cantonese:

```console
$ python -m cantohangul 한국어 학교 같이 읽어 십만 좋아
한국어 → [한구거]
  · 연음：收音搬去下一個音節做聲母，好似廣東話連讀咁順過去。
학교 → [학꾜]
  · 경음화：前面係 ㄱ/ㄷ/ㅂ 收音，後面個聲母會變緊音（된소리）。
같이 → [가치]
  · 구개음화：ㄷ/ㅌ 收音撞到 ㅣ，會變 ㅈ/ㅊ。
읽어 → [일거]
  · 연음：收音搬去下一個音節做聲母，好似廣東話連讀咁順過去。
십만 → [심만]
  · 비음화：收音撞到 ㄴ/ㅁ 會鼻音化：ㄱ→ㅇ、ㄷ→ㄴ、ㅂ→ㅁ。
좋아 → [조아]
  · ㅎ 탈락：ㅎ 收音喺母音前面會消失，唔使讀出嚟。
```

Covers liaison （연음）, batchim neutralisation （받침 중화）, tensification
（경음화）, nasalisation （비음화）, liquidisation （유음화）, palatalisation
（구개음화）, aspiration （격음화） and ㅎ-deletion — the eight changes a
beginner meets in their first month of listening.

### 2. 해요체 ⇄ 반말, side by side from day one

Politeness is not decoration in Korean, and Cantonese has no direct
equivalent. The phrase table and converters teach both tracks together:

```python
from cantohangul import to_casual, to_polite
to_casual("감사합니다")   # "고마워"
to_polite("맛있어")       # "맛있어요"
```

### 3. Spaced repetition with a finish line

An SM-2 scheduler whose daily queue is capped, because a 30-minute
session you complete beats an endless backlog you avoid:

```python
from cantohangul.srs import Card, due_today
cards = [Card("물", "水"), Card("밥", "飯")]
today = due_today(cards, limit=20)   # never more than 20
```

### 4. Open data

`data/vocabulary.json` and `data/sound_changes.json` are plain JSON that
any app, flashcard deck, or website can build on — Korean, Cantonese
gloss, and category, with no English pivot language in between.

## Quick start

No dependencies. Python 3.10+.

```bash
git clone https://github.com/tutorwhn/cantohangul.git
cd cantohangul
python -m cantohangul 한국어 학교 같이
python -m unittest discover -s tests   # 15 tests
```

## Design principles

- **Listening and speaking first.** Reading rules serve pronunciation,
  not the other way round.
- **Cantonese is the explanation language**, not a translation target.
  If an explanation only makes sense via English, it's rewritten.
- **Every rule shows its work.** Learners see which sound change fired,
  so patterns transfer to words they've never seen.
- **Sessions have an end.** Daily work is capped and countable.

## Roadmap

- [ ] Jyutping-based pronunciation hints for every jamo
- [ ] Verb conjugation tables （해요체 / 반말 / 합니다체）
- [ ] Listening drills generated from the sound-change data
- [ ] 1,000-word everyday vocabulary set with example sentences
- [ ] Web demo so learners can try it without installing Python

## Contributing

Native Korean speakers, Cantonese-speaking teachers, and fellow learners
are all welcome — especially corrections. If a pronunciation or gloss is
wrong, that's a bug; open an issue. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT — see [LICENSE](LICENSE). Build on it, teach with it, ship it.
