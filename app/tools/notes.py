"""Task-scoped notes. The Agent creates a fresh list for each user task."""


def save_note(notes: list[str], note: str) -> str:
    note = note.strip()
    if not note:
        raise ValueError("A note cannot be empty.")
    if len(note) > 500:
        raise ValueError("A note must be 500 characters or fewer.")
    notes.append(note)
    return f"Saved note {len(notes)}."


def read_notes(notes: list[str]) -> str:
    return "\n".join(f"{i}. {note}" for i, note in enumerate(notes, 1)) or "There are no notes yet."
