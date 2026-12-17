import pytest
from app.services.agent import AgentService


class FakeClient:
    def __init__(self):
        self.calls = 0

    async def complete(self, messages, tools):
        self.calls += 1
        if self.calls == 1:
            arguments = '{"expression":"6 * 7"}'
            return {"choices": [{"message": {"role": "assistant", "content": None, "tool_calls": [{"id": "call-1", "type": "function", "function": {"name": "calculator", "arguments": arguments}}]}}]}
        return {"choices": [{"message": {"role": "assistant", "content": "The result is 42.", "tool_calls": []}}]}


@pytest.mark.asyncio
async def test_agent_executes_tool_then_returns_answer():
    client = FakeClient()
    result = await AgentService(client=client, max_steps=3).run("What is 6 times 7?")
    assert result["answer"] == "The result is 42."
    assert result["actions"][0]["observation"] == "42"
    assert result["steps"] == 2
