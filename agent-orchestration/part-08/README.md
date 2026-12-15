# Agent Orchestration, Part 8: Agent Handoff

Files for the video "Agent Handoff: Pass the Work On Without Losing the Thread" (The AI Toolbox).

- `handoff.md`: an example handoff note (Markdown, no headings needed) for an invented small shop that sells handmade mugs. The research agent fills it in when it's done; the writer opens it first. Five rows: Goal, Done, Open, Files, Hand back.
- The writer subagent is below. It goes in `.claude/agents/writer.md`.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It drafts a handoff note for your own two agents and the one line the receiving subagent needs, and changes a file only after you say yes. It starts no agent.

## The writer opens the note first: `.claude/agents/writer.md` (example, not run)

```markdown
---
name: writer
description: Writes one mug page from handoff.md and saves it in pages/. Use for writing mug pages.
tools: Read, Write
---

Open handoff.md first and follow it.
```

Our example, written from Claude Code's docs (2026-12-15); the shop is invented. Not run.

Why one line: a subagent you define "starts with a fresh, isolated context window. It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read. Claude composes a delegation message that summarizes the task, and the subagent works from there." It does still load its own prompt (the Markdown body above), your CLAUDE.md files and a git status snapshot. The docs' advice for anything it must know: "restate it in the prompt you give Claude when delegating." The note file is that, written down where every run can find it. When it's done, the subagent "returns only the summary" to the main conversation.

The exception is a fork (`/subtask`, or one Claude starts while fork mode is on): it "inherits the entire conversation so far instead of starting fresh", and only its final result comes back.

## What each tool passes by default (checked 2026-12-15)

- **OpenAI Agents SDK** (MIT): "When a handoff occurs, it's as though the new agent takes over the conversation, and gets to see the entire previous conversation history. If you want to change this, you can set an input_filter." The filter is a function you write; `agents.extensions.handoff_filters.remove_all_tools` is a ready one that drops tool calls from the history. `input_type` lets the model attach small metadata to the handoff ("reason, language, priority, or summary"), passed to your `on_handoff` callback; it doesn't replace what the next agent sees. Nested handoff history (`RunConfig.nest_handoff_history`) is an opt-in beta, "disabled by default". https://openai.github.io/openai-agents-python/handoffs/
- **Claude Code subagents**: a fresh context with the task message Claude writes, its own prompt, CLAUDE.md and git status; a summary comes back. Control stays with your main conversation, so this is closer to OpenAI's "agents as tools" than to an OpenAI handoff. https://code.claude.com/docs/en/sub-agents
- **Microsoft's Azure Architecture Center** (its handoff pattern: "Full control transfers from one agent to another agent"): "decide what context the next agent requires to be effective. In some scenarios, you need the full, raw context gathered so far. In other scenarios, a compacted version, such as a summary of prior agent outputs, is more appropriate." It also warns: "Avoiding an infinite handoff loop or avoiding excessive bouncing between agents is challenging." https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns
- **Anthropic's research system** (2025-06-13): "Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries. Without detailed task descriptions, agents duplicate work, leave gaps, or fail to find necessary information." On the way back: "Subagents call tools to store their work in external systems, then pass lightweight references back to the coordinator." Cost: "multi-agent systems use about 15x more tokens than chats" (their data). https://www.anthropic.com/engineering/multi-agent-research-system

## Five open-source tools with handoffs (licences checked 2026-12-15 with the GitHub API; none archived; none installed or run)

Check each before installing: who makes it, its licence, and what its install step runs. Each is a normal package install from its maker; none pipes a remote script into a shell. None of them is made by Anthropic.

- OpenAI Agents SDK for Python (OpenAI, MIT): agents with "instructions, tools, guardrails, and handoffs"; handoffs and input filters as above. Install: `pip install openai-agents`. https://github.com/openai/openai-agents-python
- OpenAI Agents SDK for JavaScript and TypeScript (OpenAI, MIT): the same handoffs in TypeScript. Install: `npm install @openai/agents zod`. https://github.com/openai/openai-agents-js
- Microsoft Agent Framework (Microsoft, MIT): "graph-based workflows supporting sequential, concurrent, handoff, and group collaboration patterns". Install: `pip install agent-framework`. https://github.com/microsoft/agent-framework
- Agent Development Kit, ADK (Google, Apache-2.0): its `transfer_to_agent` tool's own description says "Use this tool to hand off control to another agent"; the README also lists a "Task API: Structured agent-to-agent delegation". Install: `pip install google-adk`. https://github.com/google/adk-python
- LangGraph (LangChain, MIT): agents as graph nodes; LangChain's docs on handoffs between them: "you must explicitly decide what messages pass between agents". Install: `pip install -U langgraph`. https://github.com/langchain-ai/langgraph

Not listed: LangGraph Swarm (langchain-ai/langgraph-swarm-py, MIT) is archived on GitHub.

Written from these sources, checked 2026-12-15:
- OpenAI Agents SDK docs, Handoffs: https://openai.github.io/openai-agents-python/handoffs/
- Claude Code docs, Create custom subagents: https://code.claude.com/docs/en/sub-agents
- Microsoft Learn, AI agent orchestration patterns (the page shows 2026-02-12): https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns
- Anthropic, How we built our multi-agent research system (2025-06-13): https://www.anthropic.com/engineering/multi-agent-research-system
- LangChain docs, Handoffs (MIT): https://github.com/langchain-ai/docs/blob/main/src/oss/langchain/multi-agent/handoffs.mdx

The mug shop, its agents, the file names and the note's rows are our example, not defaults from any tool. Making your first subagent is covered in our Claude Agents series, Part 2; agents as tools versus handoffs in this series' Part 1.

Nothing here was run for the video. Not affiliated with Anthropic, OpenAI, Microsoft, LangChain or Google.
