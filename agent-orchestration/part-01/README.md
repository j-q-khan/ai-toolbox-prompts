# Agent Orchestration, Part 1: Agent Orchestration Explained

Files for the video "Agent Orchestration Explained: How AI Agents Work as a Team" (The AI Toolbox).

- `team-plan.md`: an example orchestration plan for an invented small shop adding a new handmade mug. Four jobs (research, write the page, check, publish), the style (agents as tools: one manager agent keeps control), who checks, what's fixed in code and what the model decides, and a cost note. Copy it and fill it in for your own task. It's a plan sheet, not a program: there's nothing to run.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It asks about your task, tells you honestly whether one agent would be enough, and writes one `team-plan.md` in a folder you name, only after you say yes. It starts no agents and installs nothing.

Written from these sources, checked 2026-12-15:
- Anthropic, "How we built our multi-agent research system" (13 June 2025): https://www.anthropic.com/engineering/multi-agent-research-system
- Anthropic, "Building effective agents" (19 December 2024): https://www.anthropic.com/engineering/building-effective-agents
- OpenAI Agents SDK docs, "Agent orchestration": https://openai.github.io/openai-agents-python/multi_agent/

The token numbers in the cost note are Anthropic's, measured against chats: agents about 4x the tokens of a chat, multi-agent systems about 15x.

Nothing here was run for the video. Not affiliated with Anthropic, OpenAI, LangChain, CrewAI or Microsoft.
