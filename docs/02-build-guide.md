# Chapter 2 — Build the NanoGPT Agent

This chapter walks through the repository as a small learning project. Read the commits in order where possible: each change introduces one idea.

## 1. Prepare the environment

Use Python 3.10 or newer.

```bash
git clone https://github.com/milos-dev1/nanogpt-ai-agent-starter.git
cd nanogpt-ai-agent-starter

python3 -m venv .venv
source .venv/bin/activate       # Windows: .venv\\Scripts\\activate
python -m pip install --upgrade pip
pip install -r requirements.txt

cp .env.example .env
```

Open `.env` and set the API key and model ID from your NanoGPT account:

```env
NANOGPT_API_KEY=your_api_key
NANOGPT_MODEL=your_model_id
NANOGPT_BASE_URL=https://api.nano-gpt.com/api/v1
AGENT_MAX_STEPS=4
```

Do not commit `.env`. The repository's `.gitignore` excludes it.

## 2. Understand the configuration

`app/config.py` reads environment variables into one settings object. This keeps configuration in one place and makes it possible to change the model or action limit without editing the agent code.

The maximum step setting is deliberately small. A beginner should be able to understand and observe each model decision.

## 3. Connect to NanoGPT

`app/clients/nanogpt.py` sends an HTTP request to the Chat Completions endpoint.

At a high level, the request contains:
- a model identifier,
- the conversation messages,
- tool schemas,
- and the automatic tool-choice setting.

The response contains a message. That message may contain normal text or one or more structured tool calls.

The client is a small adapter rather than a large framework. This makes the network boundary visible and easier to debug.

## 4. Define local tools

Look at `app/tools/`.

### Calculator

The calculator parses the expression into a Python abstract syntax tree (AST). It accepts only numeric constants and selected arithmetic operators. It does not call `eval()` and rejects function calls, imports, attribute access, and other Python syntax.

### Text statistics

The text statistics tool is intentionally simple. It demonstrates how a normal Python function can become an agent capability.

### Notes

The notes tool receives a list owned by one agent run. Saving and reading notes demonstrates short-term memory without introducing a database.

### Registry

`registry.py` is the boundary between model requests and Python functions. It checks the tool name and argument shape before dispatching. A model cannot request a shell command or an arbitrary Python function because neither is registered.

## 5. Build the agent loop

Open `app/services/agent.py`.

The service begins with a system instruction and the user's task. Each iteration follows these steps:

1. Send the current messages and available tool schemas to NanoGPT.
2. Read the assistant message.
3. If there are no tool calls, return the final answer.
4. Otherwise, add the assistant tool-call message to the conversation.
5. Execute each requested tool through the registry.
6. Add each tool result as a tool message.
7. Continue until the model responds or the step budget is exhausted.

The tool result is important: the model should base its next decision on what the application actually observed, not on an assumption that the tool succeeded.

## 6. Expose the agent through FastAPI

`app/main.py` creates the web application and exposes:
- `GET /` — the browser interface,
- `GET /health` — a simple health check,
- `POST /api/agent` — runs one task.

The request and response shapes live in `app/schemas.py`. Pydantic validates incoming task length and structures the response.

## 7. Understand the browser interface

The files in `app/static/` provide a small HTML, CSS, and JavaScript interface. The browser sends the task to `/api/agent), then displays the final answer and action history.

The browser does not decide which tool to run. That decision happens in the agent service. The server remains responsible for validating and executing every tool call.

## 8. Run the application

```bash
uvicorn app.main:app --reload
```

Open http://localhost:8000. You can also inspect the automatically generated API documentation at http://localhost:8000/docs.

Try these tasks:

- `Calculate (18 * 7) + 12.`
- `Count the words in: Agents can use tools to complete tasks.`
- `Save a note that my next lesson is evaluation, then read my notes.`

The model may phrase its tool calls differently. Check the action history to see what it actually requested and what the tools returned.

## 9. Run tests without paying for model requests

```bash
pytest -q
```

The agent test uses a fake client that returns a predictable tool call and then a final answer. This lets us test the control flow without a NanoGPT API key.

Tool tests check arithmetic, reject unsafe Python syntax, validate text statistics, and exercise the note registry.

## 10. Trace the project through its files

| File | Responsibility |
|---|---|
| `app/config.py` | Reads environment configuration |
| `app/clients/nanogpt.py` | Communicates with NanoGPT |
| `app/tools/calculator.py` | Safe arithmetic |
| `app/tools/text_stats.py` | Text analysis |
| `app/tools/notes.py` | Task-scoped notes |
| `app/tools/registry.py` | Tool schemas and dispatch |
| `app/services/agent.py` | Agent decision/action loop |
| `app/schemas.py` | HTTP data validation |
| `app/main.py` | FastAPI routes |
| `app/static/` | Browser UI |
| `tests/` | Automated checks |

## 11. Experiments for learners

After the starter works, try one change at a time:

1. Add a unit-conversion tool with a strict input schema.
2. Add a tool that searches a small local JSON file.
3. Change the system prompt and compare the tool choices.
4. Reduce the step limit and observe what happens.
5. Add tests for malformed JSON and unknown tool names.

Do not add unrestricted shell or file-system tools just to make the agent appear more powerful. A useful agent is one whose capabilities are explicit, testable, and limited to the task.

## 12. What this starter does not include

This is a local, single-user educational application. Notes are temporary. It does not include authentication, durable storage, multi-user isolation, usage metering, or production monitoring. Do not expose it publicly without designing and implementing those controls first.
