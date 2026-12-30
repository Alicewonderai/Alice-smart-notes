# Usage

The application uses Python 3.10+ and no third-party packages.

## Add a note

```bash
python -m src.notes add "Reading list" --body "Python, C, and C++"
```

## List notes

```bash
python -m src.notes list
```

## Search notes

```bash
python -m src.notes search python
```

## Choose a different data file

Pass `--file` before the command:

```bash
python -m src.notes --file ./my-notes.json list
```

The default data path is `data/notes.json`. Keep personal notes out of public commits.
