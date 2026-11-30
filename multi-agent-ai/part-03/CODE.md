# Full code: LLM Agent From Scratch: The Loop, Tools and Memory in Plain Python

Written for this video from Anthropic's Python SDK and tool-use docs (anthropic 2.14.0, checked 2026-11-29). agent.py is ours, built from the docs' tool definition, tool_use and tool_result shapes and the docs' loop, with a turn cap added; it was checked with python -m py_compile and never run against the real API. Use a scratch folder and a throwaway key with a spend limit.

### 1. setup-commands.txt
```
# Setup for agent.py (anthropic 2.14.0, Python 3.10 or later), checked 2026-11-29.
# The venv and key lines are from Anthropic's docs (Agent SDK quickstart); the install line
# is from Anthropic's Python SDK docs, pinned to the version that was newest when checked.

# 1. A new, empty scratch folder (not your home folder, not real work)
mkdir agent-from-scratch
cd agent-from-scratch

# 2. A virtual environment, switched on
# Windows (PowerShell):
py -m venv .venv
.venv\Scripts\Activate.ps1
# If PowerShell blocks Activate.ps1, run this first:
#   Set-ExecutionPolicy -Scope Process RemoteSigned
# Mac (Terminal):
python3 -m venv .venv
source .venv/bin/activate

# 3. Anthropic's Python SDK, one exact version
pip install anthropic==2.14.0

# 4. A throwaway API key, for this terminal window only
#    Make it at platform.claude.com, and set a low monthly spend limit at
#    platform.claude.com/settings/spend-limits
#    (the terminal keeps this line in its history too: one more reason to delete the key after)
# Windows (PowerShell):
$env:ANTHROPIC_API_KEY = "your-throwaway-key"
# Mac (Terminal):
export ANTHROPIC_API_KEY=your-throwaway-key

# 5. Save agent.py from our GitHub folder in this folder, then check it
#    without calling the model (costs nothing)
python -m py_compile agent.py

# 6. Run the agent (this calls the model and costs a little money)
python agent.py

# 7. When you've finished: switch the key off (or close the window),
#    then delete the key on platform.claude.com
# Windows (PowerShell):
Remove-Item Env:ANTHROPIC_API_KEY
# Mac (Terminal):
unset ANTHROPIC_API_KEY
```

### 2. agent.py
```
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
```

### 3. example-output.txt
```
Example output (not run; the model's wording and the number of turns will differ)

Plan:
1. Look up the price of rye, spelt and white flour.
2. Compare the three prices.
3. Name the cheapest.
Turn 1: get_flour_price {"flour": "rye"}
Turn 1: get_flour_price {"flour": "spelt"}
Turn 1: get_flour_price {"flour": "white"}
White flour is cheapest at 2.80 dollars a kilo, against 4.20 for rye and 5.10 for spelt.
Plan:
1. Check my notes for the flour I picked.
2. Look up its price.
3. Multiply it by 10.
Turn 1: get_flour_price {"flour": "white"}
10 kilos of white flour would cost 28.00 dollars.

With MAX_TURNS = 1 (the cap test), the first task ends like this instead:
Turn 1: get_flour_price {"flour": "rye"}
Turn 1: get_flour_price {"flour": "spelt"}
Turn 1: get_flour_price {"flour": "white"}
Stopped at the turn cap of 1.
```

### 4. safety-checklist.md
```
# Agent from scratch: safety checklist (facts checked 2026-11-29)

## Before you run it
- [ ] A new, empty scratch folder, not your home folder and not real work.
- [ ] A virtual environment, switched on: you see (.venv) before your prompt.
- [ ] One exact version: pip install anthropic==2.14.0 (Python 3.10 or later).
- [ ] A throwaway API key with a low monthly spend limit (platform.claude.com/settings/spend-limits).
- [ ] The key in ANTHROPIC_API_KEY for this terminal only. Never in agent.py, a prompt or a file you might share.
- [ ] python -m py_compile agent.py passes. It checks the file without calling the model.

## In the code
- [ ] A turn cap: the loop is a for loop over MAX_TURNS (5), never a loop with no limit.
- [ ] One harmless tool on made-up data: no shell, no file writes, no network beyond the model call.
- [ ] One tool_result for every tool_use block, sent back in the next user message, straight after the model's reply.
- [ ] A failed tool sends is_error set to true. The model may try again, and the turn cap limits how often.
- [ ] Memory as notes between tasks (the last 3). The message list inside a task is never trimmed in half pairs.
- [ ] A plan-first call with no tools, printed before anything else runs.

## Check it worked
- [ ] Set MAX_TURNS = 1: the first task ends with "Stopped at the turn cap of 1." Then set it back to 5.
- [ ] The second task answers from the first task's note (it knows which flour you picked).

## Adding your own tool later
- [ ] Start with read-only tools on test data. A tool that writes, sends or spends should ask you first.
- [ ] Treat what a tool brings back from outside (web pages, email, uploads) as untrusted text.
- [ ] Keep the turn cap. If you switch to the SDK's tool runner (beta), set max_iterations.

## When you've finished
- [ ] Close the terminal, or Remove-Item Env:ANTHROPIC_API_KEY (Windows) / unset ANTHROPIC_API_KEY (Mac).
- [ ] Delete the throwaway key on platform.claude.com.

Sources: platform.claude.com/docs/en/cli-sdks-libraries/sdks/python ; platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works ; platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls ; platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner ; platform.claude.com/docs/en/api/rate-limits
```
