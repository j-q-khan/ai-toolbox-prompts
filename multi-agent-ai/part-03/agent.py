# agent.py: an agent from scratch in plain Python (anthropic==2.14.0, Python 3.10 or later)
# Written for this video from Anthropic's tool-use docs, checked 2026-11-29. Not run.
# Scratch folder only. Every call costs money: use a throwaway key with a low monthly
# spend limit (platform.claude.com/settings/spend-limits), delete it when you're done,
# and keep it in the ANTHROPIC_API_KEY environment variable, never in this file.
import json

import anthropic

client = anthropic.Anthropic()  # picks up ANTHROPIC_API_KEY from the environment
MODEL = "claude-haiku-5-5"
MAX_TURNS = 5  # turn cap: the loop stops here, whatever the model wants
MEMORY_SIZE = 3  # short memory: only the last 3 notes are kept

# One harmless tool on made-up data: no shell, no files, no network
PRICES = {"rye": 4.20, "spelt": 5.10, "white": 2.80}  # Test Bakery, dollars a kilo
tools = [{
    "name": "get_flour_price",
    "description": "Get the made-up price per kilo of one flour at Test Bakery's supplier.",
    "input_schema": {
        "type": "object",
        "properties": {"flour": {"type": "string", "enum": list(PRICES)}},
        "required": ["flour"],
    },
}]
memory = []  # notes carried from one task to the next


def run_tool(name, tool_input):
    flour = tool_input.get("flour")
    if name == "get_flour_price" and flour in PRICES:
        return f"{flour}: {PRICES[flour]:.2f} dollars a kilo (made-up data)", False
    return f"No such tool or flour: {name} {flour}", True


def text_of(response):
    texts = [b.text for b in response.content if b.type == "text"]
    return "".join(texts) or "(no text)"


def ask(messages, **extra):
    return client.messages.create(model=MODEL, max_tokens=1024, messages=messages, **extra)


def run_agent(task):
    notes = "\n".join(memory) or "none yet"
    start = f"Notes from earlier tasks:\n{notes}\n\nTask: {task}"
    # Plan first: one call with no tools, so the model can only write a plan
    plan = text_of(ask([{"role": "user", "content": start + "\n\n"
                         "Write a plan of at most 3 numbered steps. Don't do the task yet."}]))
    print(f"Plan:\n{plan}")
    messages = [{"role": "user", "content": f"{start}\n\nYour plan:\n{plan}"}]
    for turn in range(MAX_TURNS):  # the loop, with its cap
        response = ask(messages, tools=tools)
        if response.stop_reason != "tool_use":  # end_turn, max_tokens, refusal: stop
            answer = text_of(response)
            memory.append(f"- {task} {answer[:200]}")
            del memory[:-MEMORY_SIZE]  # keep only the last 3 notes
            return answer
        messages.append({"role": "assistant", "content": response.content})
        results = []
        for block in response.content:
            if block.type == "tool_use":
                print(f"Turn {turn + 1}: {block.name} {json.dumps(block.input)}")
                text, failed = run_tool(block.name, block.input)
                results.append({"type": "tool_result", "tool_use_id": block.id,
                                "content": text, "is_error": failed})
        messages.append({"role": "user", "content": results})
    return f"Stopped at the turn cap of {MAX_TURNS}."


if __name__ == "__main__":
    print(run_agent("Which flour is cheapest for Test Bakery: rye, spelt or white?"))
    print(run_agent("How much would 10 kilos of the flour you picked cost?"))
