# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the Agent

```bash
# Activate the virtual environment first
source bin/activate

# Run the agent
python agent.py
```

Requires `ANTHROPIC_API_KEY` set in the environment (used implicitly by the Anthropic SDK).

## Architecture

This is a minimal single-file agentic loop (`agent.py`) using the Anthropic Python SDK.

**Flow:**
1. A hardcoded task string is passed to `run_agent()`
2. The agent sends the task + `TOOL_SCHEMAS` to Claude (`claude-opus-4-5`)
3. Claude either returns a final answer (`stop_reason == "end_turn"`) or requests tool calls
4. Tool calls are dispatched via the `TOOLS` dict, results are appended to the message history
5. The loop continues until Claude stops requesting tools

**Key components in `agent.py`:**
- `TOOLS` dict — maps tool name → Python function
- `TOOL_SCHEMAS` list — JSON schemas sent to the API describing available tools
- `run_agent(task)` — the main loop; maintains `messages` history across turns

**Adding a new tool:** define a Python function, add it to `TOOLS`, and add its JSON schema to `TOOL_SCHEMAS`.

## Dependencies

Managed via the local venv (`bin/`, `lib/`). Primary dependency: `anthropic>=0.87.0`.

```bash
pip install anthropic
```
