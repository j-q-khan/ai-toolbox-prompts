# loop_sketch.py: the agent loop in about twenty-five lines, with a pretend model.
# From AI Harness Engineering, Part 1 (Agent Harness Explained).
# Written from Anthropic's and OpenAI's docs, checked 2026-12-15. Not run for the video.
# No API key, no network, nothing to install: Python 3 only.
# The model below is a stand-in that returns two scripted replies, so you can trace the loop by hand.
# For a loop that calls a real model, see "LLM Agent From Scratch" (Multi-Agent AI, Part 3): https://youtu.be/iQFP_tttsg0
import pathlib

ALLOWED_TOOLS = {"list_files"}  # the permission check: only these tools may run


def list_files(folder="."):  # the one tool: it only lists file names, it never opens or changes a file
    return sorted(p.name for p in pathlib.Path(folder).iterdir())


TOOLS = {"list_files": list_files}


def fake_model(messages):  # stands in for the AI model: first it asks for a tool, then it answers
    if not any(m["role"] == "tool" for m in messages):
        return {"tool": "list_files", "args": {}}
    return {"text": "Done: I listed the files in this folder."}


def run(task, max_turns=5):
    messages = [{"role": "system", "content": "You are a careful coding agent."},
                {"role": "user", "content": task}]
    for _ in range(max_turns):  # the loop, with a turn limit the model can't change
        reply = fake_model(messages)
        if "tool" not in reply:  # no tool call: the model is finished
            return reply["text"]
        name = reply["tool"]
        if name in ALLOWED_TOOLS:  # the harness, not the model, decides what runs
            result = TOOLS[name](**reply["args"])
        else:
            result = "Blocked: " + name + " is not on the allowed list."
        messages.append({"role": "tool", "content": str(result)})
    return "Stopped: hit the turn limit."


if __name__ == "__main__":
    print(run("What files are in this folder?"))
