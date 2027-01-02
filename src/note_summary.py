"""Build a short plain-text summary from a note mapping."""


def summarize_note(note: dict[str, object], limit: int = 120) -> str:
    title = str(note.get("title", "Untitled")).strip() or "Untitled"
    body = " ".join(str(note.get("body", "")).split())
    if limit < 1:
        raise ValueError("limit must be positive")
    available = max(0, limit - len(title) - 2)
    excerpt = body if len(body) <= available else body[: max(0, available - 1)].rstrip() + "…"
    return title if not excerpt else f"{title}: {excerpt}"
