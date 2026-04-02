# Agentic Test

A minimal example of an AI agent loop using the [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python). Claude autonomously calls tools to complete a multi-step task.

## How it works

The agent sends a task to Claude along with a set of tool schemas. Claude decides which tools to call, the agent executes them, and the results are fed back to Claude — looping until the task is complete.

Built-in tools:
- `get_weather(city)` — returns current weather for a city
- `calculate(expression)` — evaluates a math expression
- `save_note(note)` — appends a note to `notes.txt`

## Setup

```bash
python -m venv .
source bin/activate
pip install anthropic
```

Set your API key:

```bash
export ANTHROPIC_API_KEY=your_key_here
```

## Usage

Edit the task at the bottom of `agent.py`, then run:

```bash
python agent.py
```

Example output:
```
  -> calling get_weather({'city': 'Tokyo'})
     got: It's 72°F and sunny in Tokyo.
  -> calling calculate({'expression': '72 * 2'})
     got: 144
  -> calling save_note({'note': 'Tokyo temperature (72°F) multiplied by 2 = 144°F'})
     got: Note saved.

Agent: The weather in Tokyo is 72°F and sunny. 72 × 2 = 144. I've saved the note.
```

## Adding tools

1. Define a Python function in `agent.py`
2. Add it to the `TOOLS` dict
3. Add its JSON schema to `TOOL_SCHEMAS`
