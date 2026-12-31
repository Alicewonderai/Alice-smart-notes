import tempfile
import unittest
from pathlib import Path
from src.notes import add_note
from src.export_markdown import export_markdown

class ExportMarkdownTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.source = self.root / "notes.json"
        self.destination = self.root / "exports" / "notes.md"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_exports_titles_and_bodies(self):
        add_note(self.source, "Study plan", "Practise dictionaries.")
        count = export_markdown(self.source, self.destination)
        text = self.destination.read_text(encoding="utf-8")
        self.assertEqual(count, 1)
        self.assertIn("## Study plan", text)
        self.assertIn("Practise dictionaries.", text)

    def test_empty_collection_still_creates_document(self):
        self.assertEqual(export_markdown(self.source, self.destination), 0)
        self.assertIn("# My Notes", self.destination.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
