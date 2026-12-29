import unittest

from cantohangul import compose, decompose, pronounce, to_casual, to_polite
from cantohangul.srs import Card, due_today
from datetime import date, timedelta


class TestDecompose(unittest.TestCase):
    def test_round_trip(self):
        for char in "한국어학교같이읽어부엌":
            self.assertEqual(compose(*decompose(char)), char)

    def test_non_hangul(self):
        self.assertIsNone(decompose("A"))


class TestPronounce(unittest.TestCase):
    def check(self, word, spoken, rule=None):
        result, rules = pronounce(word)
        self.assertEqual(result, spoken, word)
        if rule:
            self.assertIn(rule, rules, word)

    def test_liaison(self):
        self.check("한국어", "한구거", "liaison")
        self.check("읽어", "일거", "liaison")  # double final splits

    def test_neutralisation(self):
        self.check("부엌", "부억", "neutralisation")
        self.check("옷", "옫", "neutralisation")

    def test_tensification(self):
        self.check("학교", "학꾜", "tensification")

    def test_nasalisation(self):
        self.check("십만", "심만", "nasalisation")
        self.check("학년", "항년", "nasalisation")

    def test_liquidisation(self):
        self.check("신라", "실라", "liquidisation")

    def test_palatalisation(self):
        self.check("같이", "가치", "palatalisation")

    def test_h_deletion_and_aspiration(self):
        self.check("좋아", "조아", "h_deletion")
        self.check("좋고", "조코", "aspiration")

    def test_no_change(self):
        self.check("바다", "바다")


class TestSpeechLevels(unittest.TestCase):
    def test_phrase_table(self):
        self.assertEqual(to_casual("감사합니다"), "고마워")
        self.assertEqual(to_polite("고마워"), "감사합니다")

    def test_patterns(self):
        self.assertEqual(to_casual("맛있어요"), "맛있어")
        self.assertEqual(to_polite("맛있어"), "맛있어요")


class TestSrs(unittest.TestCase):
    def test_intervals_grow(self):
        card = Card("물", "水")
        today = date(2026, 12, 29)
        card.review(5, today)
        self.assertEqual(card.interval_days, 1)
        card.review(5, today)
        self.assertEqual(card.interval_days, 6)

    def test_lapse_resets(self):
        card = Card("물", "水", repetitions=3, interval_days=20)
        card.review(1, date(2026, 12, 29))
        self.assertEqual(card.repetitions, 0)

    def test_daily_cap(self):
        today = date(2026, 12, 29)
        cards = [Card(str(i), "", due=today - timedelta(days=1))
                 for i in range(50)]
        self.assertEqual(len(due_today(cards, limit=20, today=today)), 20)


if __name__ == "__main__":
    unittest.main()
