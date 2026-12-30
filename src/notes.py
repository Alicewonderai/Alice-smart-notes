"""A small local JSON-backed notes command line app."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def load_notes(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"Notes file is not valid JSON: {path}") from error
    if not isinstance(data, list):
        raise ValueError("Notes file must contain a JSON list.")
    return data


def save_notes(path: Path, notes: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(notes, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8")


def add_note(path: Path, title: str, body: str = "") -> dict[str, Any]:
    if not title.strip():
        raise ValueError("A note title cannot be empty.")
    notes = load_notes(path)
    next_id = max((note.get("id", 0) for note in notes), default=0) + 1
    note = {"id": next_id, "title": title.strip(), "body": body.strip()}
    notes.append(note)
    save_notes(path, notes)
    return note


def search_notes(path: Path, query: str) -> list[dict[str, Any]]:
    needle = query.casefold()
    return [note for note in load_notes(path)
            if needle in note.get("title", "").casefold()
            or needle in note.get("body", "").casefold()]


def main() -> None:
    parser = argparse.ArgumentParser(description="Alice's local notes")
    parser.add_argument("--file", type=Path, default=Path("data/notes.json"))
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="create a note")
    add.add_argument("title")
    add.add_argument("--body", default="")

    commands.add_parser("list", help="list all notes")

    search = commands.add_parser("search", help="search titles and bodies")
    search.add_argument("query")

    args = parser.parse_args()
    if args.command == "add":
        note = add_note(args.file, args.title, args.body)
        print(f"Saved note #{note['id']}: {note['title']}")
    elif args.command == "list":
        for note in load_notes(args.file):
            print(f"#{note['id']} {note['title']}")
    else:
        for note in search_notes(args.file, args.query):
            print(f"#{note['id']} {note['title']} — {note['body']}")


if __name__ == "__main__":
    main()
