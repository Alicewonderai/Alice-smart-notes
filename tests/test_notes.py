import tempfile
import unittest
from pathlib import Path

from src.notes import add_note, load_notes, search_notes


class NotesTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.path = Path(self.temp_dir.name) / "nested" / "notes.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_missing_file_is_empty(self):
        self.assertEqual(load_notes(self.path), [])

    def test_add_note_creates_parent_and_persists(self):
        note = add_note(self.path, "Learning", "Practise Python")
        self.assertEqual(note["id"], 1)
        self.assertEqual(load_notes(self.path)[0]["title"], "Learning")

    def test_ids_increase(self):
        add_note(self.path, "One")
        second = add_note(self.path, "Two")
        self.assertEqual(second["id"], 2)

    def test_search_is_case_insensitive(self):
        add_note(self.path, "Study Plan", "Read about JSON")
        self.assertEqual(len(search_notes(self.path, "json")), 1)

    def test_blank_title_is_rejected(self):
        with self.assertRaises(ValueError):
            add_note(self.path, "  ")


    def test_invalid_json_is_rejected(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text("{not valid json", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "not valid JSON"):
            load_notes(self.path)

    def test_non_list_json_is_rejected(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text('{"title": "not a list"}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "JSON list"):
            load_notes(self.path)

    def test_unicode_content_round_trips(self):
        note = add_note(self.path, "Café 🌷", "こんにちは, Alice!")
        loaded = load_notes(self.path)
        self.assertEqual(loaded[0]["title"], note["title"])
        self.assertEqual(loaded[0]["body"], note["body"])


if __name__ == "__main__":
    unittest.main()
