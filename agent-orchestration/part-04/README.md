# Agent Orchestration, Part 4: Orchestrator Agent in Claude Code

Files for the video "Orchestrator Agent in Claude Code: One Claude That Hands Out the Work" (The AI Toolbox).

- `mug-orchestrator.md`: an example orchestrator for an invented small shop adding a new handmade mug. It does none of the work itself: it hands research, writing and checking to three subagents, gives each only what it needs, and merges the result into `page.md`. It never publishes; a person does that. Put the mug's facts in a `mug.txt` in your project folder.
- The three worker files are below. All four go in your project's `.claude/agents/` folder.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It helps you split a job of your own into two or three workers, drafts their files and an orchestrator, and saves them only after you say yes. It starts no agent.

## The three workers (examples, not run)

`.claude/agents/researcher.md`
```markdown
---
name: researcher
description: Pulls a product's facts from a file into a short list. Use for the research step.
tools: Read
model: haiku
---

Load the file you're given. Return only its facts, as a short list.
Invent nothing. Change no files.
```

`.claude/agents/writer.md`
```markdown
---
name: writer
description: Writes a product page from a list of facts. Use for the writing step.
tools: Read
---

Write the page from the facts you're given, and only those.
Return the page text. Don't save or publish anything.
```

`.claude/agents/checker.md`
```markdown
---
name: checker
description: Checks a product page against its facts. Use for the checking step.
tools: Read
---

Compare the page with the facts you're given.
Return a list of problems, or "no problems". Change nothing.
```

## Start it

From your project folder, in your terminal:

```text
claude --agent mug-orchestrator
```

Then ask it to make the page for the mug in `mug.txt`.

- `--agent` runs your whole session as the orchestrator. Its `tools: Agent(researcher, writer, checker)` line limits it to those three workers only when it runs this way ("The `Agent(agent_type)` allowlist syntax applies only to an agent running as the main thread with `claude --agent`").
- Each worker "does that work in its own context and returns only the summary".
- Cost: "each subagent spends tokens of its own while it runs". For simple subagent tasks the cost guide says "specify `model: haiku`", which the researcher does.
- Nesting: "By default, a subagent can spawn subagents of its own, up to three layers below the main conversation." Set the environment variable `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` to `1` to turn nesting off. A worker without `Agent` in its tools can't start any (none of these three can).
- The checker has no Edit or Write tool, so it can only report.

## Five open-source repos for handing work to agents (licences checked 2026-12-15; none installed or run)

Check each before installing: who makes it, its licence, and what its install step runs.

- Claude Agent SDK for Python (Anthropic, MIT): Claude Code's agent loop as a Python library, with programmatic subagents. Install: `pip install claude-agent-sdk` (its README: "The Claude Code CLI is automatically bundled with the package"). https://github.com/anthropics/claude-agent-sdk-python
- OpenAI Agents SDK (OpenAI, MIT): "A lightweight, powerful framework for multi-agent workflows"; a manager agent can call specialists as tools ("Agents as tools"). Install: `pip install openai-agents`. https://github.com/openai/openai-agents-python
- Deep Agents (LangChain, MIT): an agent harness with "Sub-agents — delegate tasks to agents with isolated context windows". Install: `uv add deepagents`. Its README also offers a coding agent installed by piping a script into bash; read any such script first. https://github.com/langchain-ai/deepagents
- agents (wshobson, MIT, community): plugins of agents, skills and commands for Claude Code and other coding tools, written in Markdown; installed through Claude Code's plugin marketplace. Plugins can add hooks and servers: read what each adds first. https://github.com/wshobson/agents
- awesome-claude-code-subagents (VoltAgent, MIT, community): a collection of ready-made Claude Code subagent files, installed as plugins (`claude plugin marketplace add VoltAgent/awesome-claude-code-subagents`, then `claude plugin install <plugin-name>`). Read a subagent's tools line before using it. https://github.com/VoltAgent/awesome-claude-code-subagents

Left out: langchain-ai/langgraph-supervisor-py (archived on GitHub).

Written from these sources, checked 2026-12-15 (Claude Code v2.1.347, released 14 December 2026):
- Claude Code docs, Create custom subagents: https://code.claude.com/docs/en/sub-agents
- Claude Code docs, Manage costs: https://code.claude.com/docs/en/costs
- Anthropic, Building effective agents (19 December 2024): https://www.anthropic.com/engineering/building-effective-agents

The mug shop, its workers and their wording are our example, not defaults from any tool. Making your first subagent is covered in our Claude Agents series, Part 2.

Nothing here was run for the video. Not affiliated with Anthropic, OpenAI, LangChain, VoltAgent, or the maker of wshobson/agents.
