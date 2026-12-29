import unittest

from slugify import slugify


class SlugifyTests(unittest.TestCase):
    def test_accents_and_punctuation(self):
        self.assertEqual(slugify("Café crème : édition #1 !"), "cafe-creme-edition-1")

    def test_custom_separator(self):
        self.assertEqual(slugify("Notes du jour", separator="_"), "notes_du_jour")

    def test_empty_value(self):
        self.assertEqual(slugify("..."), "")


if __name__ == "__main__":
    unittest.main()
