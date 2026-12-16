# Agent Orchestration, Part 14: Dynamic Workflows in Claude Code

Files for the video "Dynamic Workflows in Claude Code: Let Claude Write the Orchestration" (The AI Toolbox).

- `mug-pages.js`: an example saved workflow script, in the shape Claude Code's docs show. It belongs in `.claude/workflows/` in your repo (shared with everyone who clones it) or `~/.claude/workflows/` in your home folder (only yours), and then runs as `/mug-pages`. Example, not run. The mug shop, `mugs/new.csv`, `notes/` and `drafts/` are invented.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It drafts a script like this one for your own job and saves it only after you say yes. It starts no workflow and no agent.

You don't have to write a script to use dynamic workflows: Claude writes one for the job you describe. This file is here so you can see what Claude writes, compare it with your own runs, and keep a copy.

## How to ask for a workflow (Claude Code docs, "Orchestrate subagents at scale with dynamic workflows", checked 2026-12-15)

- Put the keyword `ultracode` in a prompt you type yourself, for example:
  `ultracode: research and write a page for each new mug in mugs/new.csv, check every page, publish nothing`
- Or ask in your own words: "use a workflow" or "run a workflow" also works.
- The keyword only counts in a prompt you type (the interactive prompt, an IDE panel, Remote Control). It doesn't start a workflow from `claude -p`, a scheduled task, or a webhook or pull request comment. To use the word without asking for a workflow, put it in backticks.
- Dynamic workflows are available on all paid Claude plans and with Anthropic API access (the docs list some cloud platforms too). "On Pro, turn them on from the Dynamic workflows row in `/config`."
- Before the run, Claude Code shows the planned phases with **Yes, run it**, **View raw script** and **No**. In auto mode you're asked on the first launch only; in manual and accept-edits modes, every run. `Ctrl+G` opens the script in your editor.

Dates: dynamic workflows were a "research preview" in the week of May 25–29, 2026 (v2.1.150 to v2.1.157); Anthropic's launch post is dated May 28, 2026 and now says "Dynamic workflows are now generally available." The keyword changed from `workflow` to `ultracode` in the week of June 1–5, 2026 (v2.1.158 to v2.1.165).

## What each part of mug-pages.js does

| Part | What it does |
|---|---|
| `export const meta = { name, description }` | Must be the first statement, a plain object with literal values. `name` becomes the command, `/mug-pages`. |
| `const list = await agent(…, { schema })` | `agent()` "spawns one subagent". This one lists the mug ids, and the `schema` makes it return JSON in that shape instead of prose. |
| `await pipeline(list.ids, id => agent(…))` | `pipeline()` "runs one per item in a list": one writer per mug, which researches the mug and writes `drafts/<id>.md`. |
| `const checks = await pipeline(list.ids, id => agent(…))` | A second pipeline: one checker per page, which changes no files and replies OK or lists each wrong price or claim. |
| `return checks.filter(Boolean)` | An `agent()` call "resolves to `null`" if it's stopped or fails, so `.filter(Boolean)` drops those slots. |

Every agent prompt says which files it may change. The script publishes nothing: the docs list "No mid-run user input" and say "For sign-off between stages, run each stage as its own workflow", so publishing is your own step after you've checked the flags.

Rules the docs give for the script: plain JavaScript with top-level `await`; no `import()`; `Date.now()`, `Math.random()` and a no-argument `new Date()` throw (so a relaunched run repeats the same calls; pass a timestamp in through `args`). Besides `agent()` and `pipeline()` you can use `parallel()`, `phase()`, `log()` and the `args` global. Before editing a saved script, the docs suggest running the bundled `/workflow-authoring` skill; after editing, `/reload-skills`.

"A workflow moves the plan into code." "A workflow script holds the loop, the branching, and the intermediate results itself, so Claude's context holds only the final answer." (Claude Code docs.)

## The cost

- "A workflow spawns many agents, so a single run can use meaningfully more tokens than working through the same task in conversation. Runs count toward your plan's usage and rate limits." (docs)
- "every subagent, and every agent a dynamic workflow spawns, sends its own requests on top of the main conversation's." (Claude Code docs, Manage costs)
- The `Large workflow` warning appears when a run "schedules more than 25 agents, or its projected token total passes 1.5 million". It is "advisory: it doesn't pause or limit the run."
- The docs' advice: "run the workflow on a small slice first, such as one directory or a narrow question." You can stop a run in `/workflows` (select it and press `x`).
- Size guideline (`/config workflowSizeGuideline=small`, or `workflowSizeGuideline` in a settings file): `small` fewer than 5 agents, `medium` fewer than 10 (the default), `large` fewer than 50, `unrestricted`. On Pro with v2.1.271 or later the default is `small`. It's advice to Claude, "not a cap".
- Limits: "Up to 16 concurrent agents by default" (`CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS`, 1 to 256, v2.1.269 or later); "1,000 `agent()` calls per run"; up to 4,096 items in one `parallel()` or `pipeline()`.
- **The gotcha:** `/effort ultracode` makes Claude plan a workflow "for each substantive task" in the session, so "each request uses more tokens and takes longer". While it's on, the `Large workflow` warning doesn't appear, the concurrent subagent limit isn't enforced for Agent-tool subagents, and auto mode doesn't ask before the first workflow launch. Turn it off with `/effort ultracode off`.
- Thariq Shihipar and Sid Bidasaria (members of technical staff at Anthropic), June 2, 2026: workflows "are not needed for every task and may end up using significantly more tokens", and you can prompt a budget such as "use 10k tokens".
- More agents cost more tokens in general: Anthropic (maker of Claude) wrote on 13 June 2025 that "multi-agent systems use about 15× more tokens than chats".

## Save a run as a command

Run `/workflows`, select the run, press `s`, and pick `.claude/workflows/` (your repo) or `~/.claude/workflows/` (only you). It then runs as `/<name>`. If a repo workflow and a personal one share a name, the repo one runs. To turn workflows off: the Dynamic workflows toggle in `/config`, `"disableWorkflows": true` in `~/.claude/settings.json`, or `CLAUDE_CODE_DISABLE_WORKFLOWS=1`.

## Left out of the video

- `/deep-research`, the bundled workflow that fans out web searches and cross-checks sources.
- Resuming a run (`p` in `/workflows`), what reruns after an edit, and runs that wait at a usage limit.
- Prompt caching in a fan-out, and distributing workflows in a plugin.

## Five open-source repos for writing orchestration in code yourself (licences checked 2026-12-15 with the GitHub API; none archived; none installed or run)

Dynamic workflows are Claude Code's own feature; none of these is made by Anthropic, and none is a drop-in replacement. They're for when you want to write the orchestration yourself. Check each before installing: who makes it, its licence, and what its install step runs.

- **smolagents** (Hugging Face, an AI model-sharing company; Apache-2.0): "a barebones library for agents that think in code". Its `CodeAgent` "writes its actions in code", the nearest open-source idea to a model writing its own steps. **Its README warns that code execution "can be a serious security concern"** and that the built-in `LocalPythonExecutor` "is not a security sandbox": run it in one of the sandboxes the README lists. Install: `pip install "smolagents[toolkit]"`. https://github.com/huggingface/smolagents
- **LangGraph** (LangChain, an AI developer-tools company; MIT): a "low-level orchestration framework" where you wire the graph of agents by hand. Install: `pip install -U langgraph`. https://github.com/langchain-ai/langgraph
- **OpenAI Agents SDK** (OpenAI, maker of ChatGPT; MIT): "A lightweight, powerful framework for multi-agent workflows", with handoffs and agents as tools. Install: `pip install openai-agents`. https://github.com/openai/openai-agents-python
- **Microsoft Agent Framework** (Microsoft; MIT): "graph-based workflows supporting sequential, concurrent, handoff, and group collaboration patterns", in Python and .NET. Install: `pip install agent-framework`. https://github.com/microsoft/agent-framework
- **CrewAI** (CrewAI Inc.; MIT): crews of role-based agents and event-driven Flows. Install: `uv tool install crewai` (a normal package install through uv). https://github.com/crewAIInc/crewAI

Written from these sources, checked 2026-12-15:
- Claude Code docs, Orchestrate subagents at scale with dynamic workflows: https://code.claude.com/docs/en/workflows
- Claude Code docs, Manage costs effectively: https://code.claude.com/docs/en/costs
- Claude Code docs, What's new, week 22: https://code.claude.com/docs/en/whats-new/2026-w22 and week 23: https://code.claude.com/docs/en/whats-new/2026-w23
- Anthropic, Introducing dynamic workflows in Claude Code (May 28, 2026): https://claude.com/blog/introducing-dynamic-workflows-in-claude-code
- Thariq Shihipar and Sid Bidasaria, A harness for every task: dynamic workflows in Claude Code (June 2, 2026): https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code/
- Anthropic, How we built our multi-agent research system (13 June 2025): https://www.anthropic.com/engineering/multi-agent-research-system
- The repos' READMEs and licences, above.

The mug shop, its files and the drawn run in the video are our example, not output from any tool; no token totals or prices are shown. Nothing here says any tool was used in production, or that workflows make agents reliable. For your first subagent, see our Claude Agents video: https://youtu.be/ftv2jAhIZHs

Nothing here was run for the video. Not affiliated with Anthropic, Hugging Face, LangChain, OpenAI, Microsoft or CrewAI.
