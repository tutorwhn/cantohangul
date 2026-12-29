# Contributing to CantoHangul

多謝你嚟幫手。Three kinds of contribution matter most:

## Corrections (most valuable)

If a pronunciation, gloss, or explanation is wrong, open an issue with
the word, what the tool produced, and what it should be. A wrong rule
teaches a thousand learners the wrong thing, so corrections outrank
features.

## Vocabulary and phrases

Add entries to `data/vocabulary.json` (Korean, Cantonese gloss,
category) or phrase pairs to `cantohangul/speech_levels.py`. Everyday
spoken Korean only — if nobody says it in a café in Seoul, it doesn't
belong in the starter set.

## Code

- No runtime dependencies; standard library only.
- Every pronunciation rule needs a test in `tests/test_hangul.py` with a
  real Korean word as the example.
- Explanations are written in Cantonese first. English is welcome as an
  addition, never as a replacement.

Run the tests before opening a pull request:

```bash
python -m unittest discover -s tests
```
