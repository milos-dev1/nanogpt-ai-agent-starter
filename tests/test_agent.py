import asyncio

from app.services.agent import AgentService


class FakeClient:
    def __init__(self, arguments='{"expression":"6 * 7"}'):
        self.calls = 0
        self.arguments = arguments

    async def complete(self, messages, tools):
        self.calls += 1
        if self.calls == 1:
            return {
                "choices": [{
                    "message": {
                        "role": "assistant",
                        "content": None,
                        "tool_calls": [{
                            "id": "call-1",
                            "type": "function",
                            "function": {
                                "name": "calculator",
                                "arguments": self.arguments,
                            },
                        }],
                    },
                }],
            }
        return {
            "choices": [{
                "message": {
                    "role": "assistant",
                    "content": "The result is 42.",
                    "tool_calls": [],
                },
            }],
        }


def test_agent_executes_tool_then_returns_answer():
    client = FakeClient()
    result = asyncio.run(
        AgentService(client=client, max_steps=3).run("What is 6 times 7?")
    )
    assert result["answer"] == "The result is 42."
    assert result["actions"][0]["observation"] == "42"
    assert result["steps"] == 2


def test_agent_handles_malformed_tool_arguments_without_crashing():
    client = FakeClient(arguments="{not valid json")
    result = asyncio.run(AgentService(client=client, max_steps=2).run("Calculate something"))
    assert result["answer"] == "The result is 42."
    assert result["actions"][0]["observation"].startswith("Tool error:")
    assert result["actions"][0]["arguments"]["_invalid_arguments"] == "{not valid json"
