"""Tool descriptions sent to the model and local dispatch logic."""
import json
from app.tools.calculator import calculate
from app.tools.text_stats import text_statistics
from app.tools.notes import save_note, read_notes

TOOL_SPECS = [
    {"type": "function", "function": {"name": "calculator", "description": "Evaluate a basic arithmetic expression.", "parameters": {"type": "object", "properties": {"expression": {"type": "string"}}, "required": ["expression"], "additionalProperties": False}}},
    {"type": "function", "function": {"name": "text_statistics", "description": "Count characters, words, and lines in text.", "parameters": {"type": "object", "properties": {"text": {"type": "string"}}, "required": ["text"], "additionalProperties": False}}},
    {"type": "function", "function": {"name": "save_note", "description": "Save a short note for this task only.", "parameters": {"type": "object", "properties": {"note": {"type": "string"}}, "required": ["note"], "additionalProperties": False}}},
    {"type": "function", "function": {"name": "read_notes", "description": "Read notes saved earlier in this task. Takes no arguments.", "parameters": {"type": "object", "properties": {}, "additionalProperties": False}}},
]


def run_tool(name: str, raw_arguments: str, notes: list[str]) -> str:
    try:
        args = json.loads(raw_arguments or "{}")
        if not isinstance(args, dict):
            raise ValueError("Tool arguments must be a JSON object.")
        if name == "calculator" and set(args) == {"expression"}:
            return calculate(str(args["expression"]))
        if name == "text_statistics" and set(args) == {"text"}:
            return json.dumps(text_statistics(str(args["text"])))
        if name == "save_note" and set(args) == {"note"}:
            return save_note(notes, str(args["note"]))
        if name == "read_notes" and not args:
            return read_notes(notes)
        raise ValueError("Unknown tool or invalid arguments.")
    except (TypeError, json.JSONDecodeError, ValueError) as exc:
        return f"Tool error: {exc}"
