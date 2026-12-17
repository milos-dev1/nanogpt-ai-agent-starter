"""Simple text analysis tool."""


def text_statistics(text: str) -> dict:
    words = text.split()
    return {
        "characters": len(text),
        "words": len(words),
        "lines": len(text.splitlines()) or (1 if text else 0),
    }
