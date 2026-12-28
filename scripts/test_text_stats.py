import unittest

from text_stats import analyze


class AnalyzeTests(unittest.TestCase):
    def test_empty_text(self):
        self.assertEqual(analyze(""), {
            "characters": 0,
            "lines": 0,
            "words": 0,
            "reading_minutes": 0,
        })

    def test_multiline_utf8_text(self):
        stats = analyze("Bonjour, monde !\nCafé noir.", words_per_minute=2)
        self.assertEqual(stats["lines"], 2)
        self.assertEqual(stats["words"], 5)
        self.assertEqual(stats["reading_minutes"], 2)


if __name__ == "__main__":
    unittest.main()
