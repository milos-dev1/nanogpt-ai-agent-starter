# NanoGPT AI Agent Starter

A small educational AI agent built with **NanoGPT**, **FastAPI**, and plain HTML/CSS/JavaScript.

Unlike a one-shot chatbot, this agent can:
1. Receive a task from a user.
2. Ask NanoGPT which tool to use.
3. Execute a safe, locally implemented tool.
4. Send the observation back to the model.
5. Repeat for a bounded number of steps, then return a final answer.

## What you will learn
- The difference between a chatbot, tool-calling assistant, and agent.
- The agent loop: decide → act → observe → decide.
- Tool schemas and argument validation.
- Short-term task memory and execution limits.
- How to test agent behavior without paid API calls.

## Architecture

```text
Browser
  |
  v
FastAPI /api/agent
  |
  v
Agent service <---- short-term task memory
  |
  +---- NanoGPT (decide / respond)
  |
  +---- Tool registry
          |-- calculator
          |-- text statistics
          |-- save note
          |-- read notes
  |
  v
Final answer + action history
```

## Quick start

Requires Python 3.10+.

```bash
git clone https://github.com/milos-dev1/nanogpt-ai-agent-starter.git
cd nanogpt-ai-agent-starter
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and provide an API key and a model ID available in your NanoGPT account:

```env
NANOGPT_API_KEY=your_key
NANOGPT_MODEL=your_model_id
NANOGPT_BASE_URL=https://api.nano-gpt.com/api/v1
```

Never commit your real `.env` file.

Run the app:

```bash
uvicorn app.main:app --reload
```

Open http://localhost:8000. API docs are at http://localhost:8000/docs.

## Run tests

```bash
pytest -q
```

Tests use a fake model client, so they do not need a NanoGPT key or paid API request.

## Example tasks
- "Calculate (18 * 7) + 12."
- "Count the words in: Agents can use tools to complete tasks."
- "Save a note that my next lesson is evaluation."
- "Read my notes."

The calculator accepts only basic arithmetic syntax and does not use Python `eval`.

## Project layout

```text
app/
  main.py              FastAPI application
  config.py            Environment configuration
  schemas.py           Request and response models
  clients/nanogpt.py   NanoGPT API adapter
  services/agent.py    Bounded agent loop
  tools/               Tool implementations and registry
  static/              Browser interface
tests/                 Automated tests
docs/                  Two learning chapters
```

## Educational limitations
This is a single-user local learning project. Notes live in memory and disappear when the process restarts. The agent is deliberately bounded by a small step limit. Add authentication, persistent storage, rate limits, monitoring, and stronger isolation before exposing a real deployment to untrusted users.

See [Chapter 1](docs/01-concepts.md) for concepts and [Chapter 2](docs/02-build-guide.md) for the step-by-step build guide.
