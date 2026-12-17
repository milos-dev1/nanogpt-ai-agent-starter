import pytest

from app.tools.calculator import calculate
from app.tools.registry import run_tool
from app.tools.text_stats import text_statistics


def test_calculator_basic_expression():
    assert calculate("(18 * 7) + 12") == "138"


def test_calculator_rejects_python_code():
    with pytest.raises(ValueError):
        calculate("__import__('os').system('echo unsafe')")


def test_calculator_rejects_large_exponent():
    with pytest.raises(ValueError):
        calculate("2 ** 100")


def test_text_statistics():
    assert text_statistics("AI agents\nuse tools") == {
        "characters": 19,
        "words": 4,
        "lines": 2,
    }


def test_notes_are_task_scoped_and_readable():
    notes = []
    assert "Saved" in run_tool("save_note", '{"note":"study agents"}', notes)
    assert "study agents" in run_tool("read_notes", "{}", notes)


def test_registry_rejects_unknown_tool():
    assert run_tool("shell", "{}", []).startswith("Tool error:")


def test_registry_rejects_non_string_calculator_argument():
    assert run_tool("calculator", '{"expression": 42}', []).startswith("Tool error:")


def test_registry_rejects_oversized_text():
    raw = '{"text":"' + ("x" * 10_001) + '"}'
    assert run_tool("text_statistics", raw, []).startswith("Tool error:")
