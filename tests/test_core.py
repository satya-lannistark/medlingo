import unittest
from lab.core import run
class CoreTests(unittest.TestCase):
    def test_bilingual(self):
        german=run({"code":"i10","language":"de"})
        english=run({"code":"I10","language":"en"})
        self.assertIn("Bluthochdruck",german["explanation"])
        self.assertIn("blood pressure",english["explanation"])
        self.assertEqual(german["source"],english["source"])
    def test_abstain(self):
        self.assertEqual(run({"code":"I10.90"})["status"],"abstain")
        self.assertEqual(run({"code":"ZZZZ"})["status"],"abstain")
    def test_invalid_language(self):
        with self.assertRaises(ValueError): run({"language":"fr"})
