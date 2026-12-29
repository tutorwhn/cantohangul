"""CLI: python -m cantohangul 한국어 학교 같이"""

import sys

from .hangul import explain


def main(argv: list[str] | None = None) -> int:
    words = argv if argv is not None else sys.argv[1:]
    if not words:
        print("用法：python -m cantohangul <韓文詞> [更多詞…]")
        print("例：  python -m cantohangul 한국어 학교 같이 읽어")
        return 2
    for word in words:
        print(explain(word))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
