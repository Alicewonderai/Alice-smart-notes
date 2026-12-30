# Alice Smart Notes 🌷

A small local-first notes project built with Python's standard library.

The first milestone is a simple command-line note manager that stores notes as JSON in a file on your computer. It is a learning project, not a cloud-sync service.

## Quick start

```bash
python -m src.notes add "First note" --body "A small step every day."
python -m src.notes list
python -m src.notes search "small"
```

See [usage](docs/usage.md) and [the storage format](docs/storage-format.md) for details.
