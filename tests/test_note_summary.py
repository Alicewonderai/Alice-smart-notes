import unittest
from src.note_summary import summarize_note


class NoteSummaryTests(unittest.TestCase):
    def test_uses_untitled_fallback(self):
        self.assertEqual(summarize_note({"body": "hello"}), "Untitled: hello")

    def test_truncates_to_limit(self):
        result = summarize_note({"title": "Study", "body": "word " * 50}, limit=24)
        self.assertLessEqual(len(result), 24)
        self.assertTrue(result.endswith("…"))

    def test_rejects_non_positive_limit(self):
        with self.assertRaises(ValueError):
            summarize_note({}, limit=0)


if __name__ == "__main__":
    unittest.main()
