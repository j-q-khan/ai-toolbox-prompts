# AI Harness Engineering, Part 1: Agent Harness Explained

Files for the video "Agent Harness Explained: The Loop, Tools and Rules Around an AI Model". Facts checked 15 December 2026 from Anthropic's Claude Code docs and engineering post, OpenAI's Codex docs and post, Birgitta Böckeler's article on martinfowler.com, and LangChain's post. Nothing here was run for the video.

An agent harness is everything around the AI model: the loop that calls it, its tools, its permissions, its instructions, and the checks on its work. Anthropic's glossary puts it in one line: "Claude Code is the harness; Claude is the model inside it."

- `harness-map.md`: each part of a harness, what it does, and where you set it in Claude Code and in Codex, from the makers' docs, with the sources' own definitions and both meanings of the word.
- `loop_sketch.py`: the agent loop in about twenty-five lines of Python, with a pretend model, so it needs no key and nothing installed. Written for the video and not run; traced by hand, it prints "Done: I listed the files in this folder." Run it with `python loop_sketch.py` in the folder you save it to. Its one tool only lists file names. For a loop that calls a real model, see "LLM Agent From Scratch" (Multi-Agent AI, Part 3): https://youtu.be/iQFP_tttsg0
- `BUILD-PROMPT.md`: a prompt for Claude Code that maps your own harness into one new file, `harness-map-mine.md`. It asks before every command, writes only that file, and never copies a secret value.

Open-source harnesses named in the video (licences checked on GitHub, 15 December 2026):
- Claude Agent SDK for Python (MIT): https://github.com/anthropics/claude-agent-sdk-python
- Codex, OpenAI's terminal coding agent (Apache-2.0): https://github.com/openai/codex
- goose, part of the Agentic AI Foundation at the Linux Foundation (Apache-2.0): https://github.com/aaif-goose/goose
- Deep Agents, from LangChain (MIT): https://github.com/langchain-ai/deepagents
- agents.md, the open format's repo (MIT): https://github.com/agentsmd/agents.md

Not affiliated with Anthropic, OpenAI, GitHub, LangChain, Thoughtworks, martinfowler.com, Terminal-Bench, the Agentic AI Foundation or the Linux Foundation. Product names are trademarks of their owners.
