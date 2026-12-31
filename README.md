# Alice Smart Notes 🌷

A small local-first notes project built with Python's standard library.

## Role in AliceAI

This project is a **possible foundation for Alice's future memory layer**. Today it is a standalone command-line note manager; it is not connected to the chatbot or an autonomous agent. Any future integration must preserve user control over what is stored, inspected, exported, and deleted.

The first milestone stores notes as JSON in a file on your computer. It is a learning project, not a cloud-sync service.

## Quick start

~~~bash
python -m src.notes add "First note" --body "A small step every day."
python -m src.notes list
python -m src.notes search "small"
~~~

See [usage](docs/usage.md) and [the storage format](docs/storage-format.md) for details.

See the [AliceAI developer architecture](https://github.com/Alicewonderai/Alicewonderai/blob/main/docs/architecture.md) for the larger system direction.
