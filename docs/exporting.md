# Exporting notes

The Markdown exporter converts the local JSON note collection into a portable text document.

Run:

    python -m src.export_markdown data/notes.json exports/notes.md

The exporter does not delete or modify the source JSON file. It creates the destination directory when needed and writes UTF-8 Markdown.

Exported Markdown is plain text. It is not encrypted, so treat it with the same care as the original notes.
