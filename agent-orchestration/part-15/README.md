# Agent Orchestration, Part 15: Agent Swarm Explained

Files for the video "Agent Swarm Explained: Many Agents at Once, and When It's a Waste" (The AI Toolbox).

- `settings.json`: the one setting that turns on Claude Code's experimental agent teams, as Claude Code's "Agent teams" docs show it. Merge its `env` block into `~/.claude/settings.json` in your home folder (only yours); don't replace the whole file. Not the project's `.claude/settings.json`: Claude Code's settings docs say most `env` values there "apply only after each teammate trusts the folder". Example, not run.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It helps you decide whether a job needs one agent, subagents or a team, drafts the team prompt, and changes your settings file only after you say yes. It starts no team and no agent.

## What "swarm" means (checked 2026-12-15)

The word is used loosely. Each maker means something different:

- **OpenAI's Swarm** (github.com/openai/swarm, MIT), titled "Swarm (experimental, educational)". An `Agent` "can at any point choose to hand off a conversation to another `Agent`", and "Only the `instructions` of the active `Agent` will be present at any given time", so it passes one conversation along rather than running many agents in parallel. Its README now says: "Swarm is now replaced by the OpenAI Agents SDK".
- **Moonshot AI's Kimi Agent Swarm.** Moonshot's K2.5 post: "Kimi K2.5 can self-direct an agent swarm with up to 100 sub-agents, executing parallel workflows across up to 1,500 tool calls", trained with "Parallel-Agent Reinforcement Learning (PARL)", which "uses a trainable orchestrator agent". Its help page (in Chinese, updated 2026-12-01) says K2.5 came out on 2026-01-27, K2.6 (released 2026-04-20) ran up to 300 sub-agents at once, Agent Swarm now runs on Kimi K3 (no count given for K3), and a swarm task uses several times the credits of a normal agent task. These are Moonshot's own claims, including its "up to 4.5x" speed figure.
- **LangChain's `langgraph-swarm-py`** defined a swarm as agents that "dynamically hand off control to one another". The repository is archived (checked 2026-12-15), so it isn't in the list below.
- **Claude Code has no swarm feature.** The only "swarm" wording in its docs is `claude-swarm`, the name of a tmux session that agent teams use for split panes. The nearest feature is **agent teams**.

## Claude Code agent teams (Claude Code docs, "Agent teams", checked 2026-12-15)

- "Agent teams are experimental and disabled by default. Enable them by setting `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` in your settings.json or environment."
- A team is a team lead (your main session), teammates, a shared task list and a mailbox. "Teammates work independently, each in its own context window, and communicate directly with each other."
- After enabling them, ask for teammates in plain words. Example prompt for the mug shop (invented): "Create an agent team of three teammates to research and write a page for each new mug in mugs/new.csv. Give each teammate its own share of the mugs and its own files in drafts/. Publish nothing."
- **The surprise:** "while agent teams are enabled, a subagent that Claude names launches as a teammate, so teams can form even when you didn't ask for one." To make named subagents launch as subagents again, set the value to `"0"`:

```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "0"
  }
}
```

- Limits: "No nested teams"; "One team per session"; `/resume` and `/rewind` "do not restore in-process teammates". Teammates need an interactive session: with `-p`, Claude doesn't spawn teammates.

## The cost

- "Agent teams use approximately 7x more tokens than standard sessions when teammates run in plan mode" (Claude Code docs, Manage costs). That figure holds only in plan mode.
- "Agent teams use significantly more tokens than a single session. Each teammate has its own context window, and token usage scales with the number of active teammates." (Agent teams docs)
- Anthropic, "How we built our multi-agent research system" (June 13, 2025): "agents typically use about 4× more tokens than chat interactions, and multi-agent systems use about 15× more tokens than chats." Its early agents "made errors like spawning 50 subagents for simple queries", so the team wrote scaling rules into the prompts: "Simple fact-finding requires just 1 agent with 3-10 tool calls, direct comparisons might need 2-4 subagents with 10-15 calls each, and complex research might use more than 10 subagents".

## Swarm or not: a decision sheet

1. Write down the job's steps and mark what each one waits on.
2. **A chain** (each step needs the one before), **same-file edits**, or **many dependencies**: one session. The docs: "For sequential tasks, same-file edits, or work with many dependencies, a single session or subagents are more effective." Anthropic: "most coding tasks involve fewer truly parallelizable tasks than research".
3. **Quick, focused helpers that only report back**: subagents.
4. **Pieces that don't need each other, where helpers should share findings**: an agent team. "Start with 3-5 teammates for most workflows." "If you have 15 independent tasks, 3 teammates is a good starting point." "Three focused teammates often outperform five scattered ones."
5. Size each piece: "Too small: coordination overhead exceeds the benefit". Give each teammate its own files.

In the video's invented mug shop, one new mug is a chain (research, write, check, publish), so it gets one agent. Forty new mugs are forty pages that don't need each other, so the shop asks for three teammates, each with its own pages. Nothing here was run, and nothing here says more agents make results reliable.

## Five open-source repos for agent teams (licences checked 2026-12-15, read as text only, none run)

| Repo | Maker | Licence | What it does | Install step (read, not run) |
|---|---|---|---|---|
| openai/swarm | OpenAI, maker of ChatGPT | MIT | A small teaching library where agents hand a conversation to each other; "replaced by the OpenAI Agents SDK" | `pip install git+https://github.com/openai/swarm.git` (installs from the repo) |
| openai/openai-agents-python | OpenAI | MIT | The OpenAI Agents SDK: agents, handoffs and agents used as tools | `pip install openai-agents` |
| langchain-ai/langgraph | LangChain, an AI developer-tools company | MIT | Agent graphs you wire by hand | `pip install -U langgraph` |
| microsoft/agent-framework | Microsoft, maker of Windows | MIT | Graph-based multi-agent workflows in Python and .NET | `pip install agent-framework` |
| crewAIInc/crewAI | CrewAI Inc., an AI-agent software company | MIT | Teams of role-based agents | `uv tool install crewai`. Its README also shows installing uv with `curl … \| sh`, a remote script piped into a shell. Don't pipe a script into your shell: install uv another way, for example `pip install uv` |

Repo check: each repo's maker, licence and install step were read as text on 2026-12-15. None is archived. Any of them runs code and calls paid model APIs once you use it: try them in a scratch folder with a throwaway key.

## Not in the video (cut for room)

Agent teams' display modes (in-process vs split panes), the shared task list and mailbox, teammates' models and permission modes, hooks for teams; Kimi's speed claims; Anthropic's 4× figure for single agents; dynamic workflows (Part 14 of this series).
