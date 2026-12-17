"""The bounded decide -> act -> observe agent loop."""
import json

from app.clients.nanogpt import NanoGPTClient
from app.config import settings
from app.tools.registry import TOOL_SPECS, run_tool

SYSTEM_PROMPT = """You are a helpful task assistant. Use the available tools when they help.
After receiving tool results, decide whether another tool is needed. When finished, answer clearly.
Notes are temporary and exist only during this task. Never claim a tool succeeded unless its result confirms it."""


class AgentService:
    def __init__(self, client=None, max_steps: int | None = None):
        self.client = client or NanoGPTClient()
        configured_steps = settings.agent_max_steps if max_steps is None else max_steps
        self.max_steps = max(1, min(configured_steps, 8))

    async def run(self, task: str) -> dict:
        # This list is intentionally created per request: it demonstrates short-term memory.
        notes: list[str] = []
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": task},
        ]
        actions = []

        for step in range(1, self.max_steps + 1):
            payload = await self.client.complete(messages, TOOL_SPECS)
            message = payload["choices"][0]["message"]
            tool_calls = message.get("tool_calls") or []
            if not tool_calls:
                return {
                    "answer": message.get("content") or "The model returned an empty answer.",
                    "actions": actions,
                    "steps": step,
                }

            messages.append(message)
            for call in tool_calls:
                function = call.get("function", {})
                name = function.get("name", "")
                raw_arguments = function.get("arguments", "{}")
                if isinstance(raw_arguments, dict):
                    arguments_json = json.dumps(raw_arguments)
                    arguments_for_history = raw_arguments
                else:
                    arguments_json = str(raw_arguments or "{}")
                    try:
                        arguments_for_history = json.loads(arguments_json)
                        if not isinstance(arguments_for_history, dict):
                            arguments_for_history = {"_invalid_arguments": arguments_json}
                    except json.JSONDecodeError:
                        arguments_for_history = {"_invalid_arguments": arguments_json}

                observation = run_tool(name, arguments_json, notes)
                actions.append({
                    "step": step,
                    "tool": name,
                    "arguments": arguments_for_history,
                    "observation": observation,
                })
                messages.append({
                    "role": "tool",
                    "tool_call_id": call.get("id", ""),
                    "content": observation,
                })

        # Do not start another tool round after the configured budget is exhausted.
        messages.append({
            "role": "user",
            "content": "The action limit has been reached. Summarize what you know without calling more tools.",
        })
        final = await self.client.complete(messages, [])
        final_message = final["choices"][0]["message"]
        return {
            "answer": final_message.get("content") or "I reached the action limit without a final response.",
            "actions": actions,
            "steps": self.max_steps,
        }
