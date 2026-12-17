"""Minimal async adapter for NanoGPT's OpenAI-compatible Chat Completions API."""
import httpx
from app.config import settings


class NanoGPTClient:
    async def complete(self, messages: list[dict], tools: list[dict]) -> dict:
        if not settings.nanogpt_api_key or not settings.nanogpt_model:
            raise RuntimeError("Configure NANOGPT_API_KEY and NANOGPT_MODEL in .env.")
        url = settings.nanogpt_base_url.rstrip("/") + "/chat/completions"
        headers = {"Authorization": f"Bearer {settings.nanogpt_api_key}"}
        payload = {"model": settings.nanogpt_model, "messages": messages, "tools": tools, "tool_choice": "auto", "temperature": 0.2}
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(url, headers=headers, json=payload)
            response.raise_for_status()
            return response.json()
