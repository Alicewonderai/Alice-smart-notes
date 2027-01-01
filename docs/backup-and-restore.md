# Back up and restore notes

Alice Smart Notes stores its notes in a local JSON file. The default location is \`data/notes.json\`, but the CLI also accepts a custom path with \`--file\`.

This guide describes a simple manual backup. It does not add cloud sync or encryption.

## 1. Create a backup

First, close any process that might be writing to the notes file. Then create a backup directory and copy the data file.

### macOS / Linux

~~~bash
mkdir -p backups
cp data/notes.json backups/notes-backup.json
~~~

### Windows PowerShell

~~~powershell
New-Item -ItemType Directory -Force backups
Copy-Item data/notes.json backups/notes-backup.json
~~~

If you use a custom path, replace \`data/notes.json\` with that path.

## 2. Verify the backup

Use the backup as the input file for the read-only list command:

~~~bash
python -m src.notes --file backups/notes-backup.json list
~~~

You can also export it to Markdown without modifying the JSON source:

~~~bash
python -m src.export_markdown backups/notes-backup.json backups/notes-backup.md
~~~

## 3. Restore a backup

1. Close the notes application.
2. Keep a copy of the current notes file in case you need to undo the restore.
3. Copy the selected backup over the intended data file.

### macOS / Linux

~~~bash
cp backups/notes-backup.json data/notes.json
~~~

### Windows PowerShell

~~~powershell
Copy-Item backups/notes-backup.json data/notes.json -Force
~~~

The parent directory must exist. If it does not, create it before copying.

## Privacy reminders

- Do not commit real notes or backup files to a public repository.
- Do not use GitHub as a backup destination for private notes.
- JSON and Markdown exports are readable plain text, not encrypted storage.
- Store backups somewhere you control and protect access to them.
- Test a restore with a disposable copy before relying on a backup.

See [usage](usage.md), [exporting](exporting.md), and [privacy and safety](privacy-and-safety.md) for related details.
