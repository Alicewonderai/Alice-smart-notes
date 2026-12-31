"""Export saved notes to a readable Markdown document."""

from pathlib import Path
from src.notes import load_notes

def export_markdown(source: Path, destination: Path) -> int:
    notes = load_notes(source)
    lines = ["# My Notes", ""]
    for note in notes:
        title = str(note.get("title", "Untitled")).strip() or "Untitled"
        body = str(note.get("body", "")).strip()
        lines.extend([f"## {title}", "", body, ""])
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return len(notes)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Export notes to Markdown")
    parser.add_argument("source", type=Path, help="JSON notes file")
    parser.add_argument("destination", type=Path, help="Markdown output file")
    args = parser.parse_args()
    print(f"Exported {export_markdown(args.source, args.destination)} notes.")
