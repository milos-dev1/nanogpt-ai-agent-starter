"""Tool descriptions sent to the model and local dispatch logic."""

import json

from app.tools.calculator import calculate
from app.tools.notes import read_notes, save_note
from app.tools.text_stats import text_statistics


MAX_TOOL_TEXT_CHARS = 10_000
MAX_NOTE_CHARS = 1_000

TOOL_SPECS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Evaluate a basic arithmetic expression.",
            "parameters": {
                "type": "object",
                "properties": {"expression": {"type": "string"}},
                "required": ["expression"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "text_statistics",
            "description": "Count characters, words, and lines in text.",
            "parameters": {
                "type": "object",
                "properties": {"text": {"type": "string"}},
                "required": ["text"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "save_note",
            "description": "Save a short note for this task only.",
            "parameters": {
                "type": "object",
                "properties": {"note": {"type": "string"}},
                "required": ["note"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_notes",
            "description": "Read notes saved earlier in this task. Takes no arguments.",
            "parameters": {
                "type": "object",
                "properties": {},
                "additionalProperties": False,
            },
        },
    },
]


def run_tool(name: str, raw_arguments: str, notes: list[str]) -> str:
    """Validate one model request before dispatching to an approved function.

    Tool schemas help the model format arguments, but they are not validation.
    Treat the actual JSON response as untrusted input and check types/limits here.
    """
    try:
        args = json.loads(raw_arguments or "{}")
        if not isinstance(args, dict):
            raise ValueError("Tool arguments must be a JSON object.")

        if name == "calculator" and set(args) == {"expression"}:
            expression = args["expression"]
            if not isinstance(expression, str):
                raise ValueError("calculator expression must be a string.")
            if len(expression) > 100:
                raise ValueError("Calculator expression is too long.")
            return calculate(expression)

        if name == "text_statistics" and set(args) == {"text"}:
            text = args["text"]
            if not isinstance(text, str):
                raise ValueError("text_statistics text must be a string.")
            if len(text) > MAX_TOOL_TEXT_CHARS:
                raise ValueError("Text is too long.")
            return json.dumps(text_statistics(text))

        if name == "save_note" and set(args) == {"note"}:
            note = args["note"]
            if not isinstance(note, str):
                raise ValueError("Note must be a string.")
            if not note.strip() or len(note) > MAX_NOTE_CHARS:
                raise ValueError("Note must contain 1 to 1,000 characters.")
            return save_note(notes, note.strip())

        if name == "read_notes" and not args:
            return read_notes(notes)

        raise ValueError("Unknown tool or invalid arguments.")
    except (TypeError, json.JSONDecodeError, ValueError) as exc:
        return f"Tool error: {exc}"
