import anthropic
import json

client = anthropic.Anthropic()

# --- Tools the agent can call ---

def calculate(expression: str) -> str:
    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception as e:
        return f"Error: {e}"

def save_note(note: str) -> str:
    with open("notes.txt", "a") as f:
        f.write(note + "\n")
    return "Note saved."

def get_weather(city: str) -> str:
    # Simulated — swap in a real API if you like
    return f"It's 72°F and sunny in {city}."

TOOLS = {
    "calculate":   calculate,
    "save_note":   save_note,
    "get_weather": get_weather,
}

TOOL_SCHEMAS = [
    {
        "name": "calculate",
        "description": "Evaluate a math expression.",
        "input_schema": {"type": "object", "properties": {"expression": {"type": "string"}}, "required": ["expression"]},
    },
    {
        "name": "save_note",
        "description": "Save a note to a file.",
        "input_schema": {"type": "object", "properties": {"note": {"type": "string"}}, "required": ["note"]},
    },
    {
        "name": "get_weather",
        "description": "Get the current weather for a city.",
        "input_schema": {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]},
    },
]

# --- The agent loop ---

def run_agent(task: str):
    messages = [{"role": "user", "content": task}]

    while True:
        response = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=1024,
            tools=TOOL_SCHEMAS,
            messages=messages,
        )

        messages.append({"role": "assistant", "content": response.content})

        # If no tool calls — we're done
        if response.stop_reason == "end_turn":
            for block in response.content:
                if hasattr(block, "text"):
                    print(f"\nAgent: {block.text}")
            break

        # Execute each tool call
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                print(f"  -> calling {block.name}({block.input})")
                result = TOOLS[block.name](**block.input)
                print(f"     got: {result}")
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": result,
                })

        messages.append({"role": "user", "content": tool_results})


# --- Run it ---
run_agent("What's the weather in Tokyo? Multiply the temperature by 2 and save the result as a note.")
