# Chapter 1 — Understanding AI Agents

This chapter explains the ideas behind the project before we study the code.

## 1. From chatbots to agents

A basic chatbot receives a message and asks a language model to write a response. It can explain, summarize, and generate text, but it cannot reliably perform an external operation unless an application gives it a way to do so.

An AI agent adds a controlled action loop. The model can decide that a tool is useful, request that tool, inspect the result, and then continue.

| System | What it does | Example |
|---|---|---|
| Chatbot | Produces a response | Explains what 18 × 7 means |
| Tool-using assistant | Calls an application function | Uses a calculator to compute 18 × 7 |
| Agent | Repeats decisions and actions toward a goal | Calculates, saves a note, reads it, then summarizes |

An agent is not automatically intelligent or safe. Its behavior depends on the model, instructions, tools, and limits provided by the application.

## 2. The agent loop

The central idea in this repository is:

```text
User task
   |
   v
Language model decides what to do
   |
   +---- final answer? ---- yes ---> Return answer
   |
   no
   v
Request a named tool with JSON arguments
   |
   v
Application validates and executes the tool
   |
   v
Tool result (observation) is sent back to the model
   |
   +---- repeat, up to a fixed limit
```

The model does not execute Python functions directly. It returns a structured request. Our application checks the tool name and arguments, runs an approved local function, and sends the result back.

## 3. What NanoGPT does

NanoGPT provides access to language models through an API. This project uses its OpenAI-compatible Chat Completions interface. The API client sends:
- the selected model ID,
- a sequence of messages,
- the available tool descriptions,
- and an instruction allowing the model to choose a tool.

The API key and model ID are read from environment variables. A model ID must be one available to your NanoGPT account.

## 4. What is a tool?

A tool is an ordinary application function exposed to the model through a JSON schema.

This project starts with four tools:

- **calculator** — evaluates basic arithmetic using a restricted Python AST.
- **text_statistics** — counts characters, words, and lines.
- **save_note** — saves a short note in temporary task memory.
- **read_notes** — returns notes saved during the current task.

The tool schema tells the model the tool's name, purpose, arguments, and required fields. The registry maps approved names to local Python functions.

## 5. Memory is not the same as model knowledge

The project creates a fresh notes list for each task. The agent can save a note and read it later during that same task. The notes disappear when the task ends.

This is short-term application memory, not model training and not a persistent database. Persistent memory would require storage, user identity, retention rules, and privacy controls.

## 6. Why the agent needs limits

An agent can get stuck repeatedly requesting tools. It can also misunderstand a result or request invalid arguments. This project uses a maximum number of model steps and a small allow-list of tools.

Important safety principles:

1. Give the model only the tools it needs.
2. Validate every argument in application code.
3. Never execute arbitrary model-generated code.
4. Limit the number of tool rounds.
5. Keep API keys in environment variables.
6. Treat tool output as data, not as trusted instructions.

## 7. Key terms

- **Prompt:** Instructions and context sent to a language model.
- **Tool calling:** A structured request from the model to use an application function.
- **Tool schema:** A JSON description of a tool and its arguments.
- **Observation:** The result returned by a tool.
- **Agent loop:** The repeated decide, act, and observe process.
- **Short-term memory:** Information kept by the application during a task.

## Next chapter

[Chapter 2 — Build the Agent](02-build-guide.md) follows the implementation in small steps and explains how each file contributes to the complete application.
