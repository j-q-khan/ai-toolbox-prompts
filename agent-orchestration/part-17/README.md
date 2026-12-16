# Agent Orchestration, Part 17: 5 Open-Source Repos to Build an Agent Team

Files for the video "5 Open-Source Repos to Build an Agent Team" (The AI Toolbox).

- `repo-check.md`: a check sheet to fill in before you install any agent repo. Example, written from what the video checked on each repo; not run.
- `BUILD-PROMPT.md`: paste it into Claude Code (the coding agent from Anthropic, maker of Claude) or another AI assistant. It asks about your team, suggests one of the five repos, and fills in `repo-check.md` for it from the repo's own pages. It installs nothing and runs no code.

Everything below was read as text on 2026-12-15 (GitHub API, README and LICENSE files). Nothing was installed or run. The mug shop in the starter ideas is invented. No repo here is claimed to make agents reliable.

## The five repos (checked 2026-12-15)

| Repo | Maker | What it's for | Licence (LICENSE file) | Archived | Last commit |
|---|---|---|---|---|---|
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | LangChain, an AI developer-tools company | "a low-level orchestration framework for building, managing, and deploying long-running, stateful agents": you draw the team as a graph of steps and arrows | MIT | no | 2026-12-15 |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | OpenAI, maker of ChatGPT | the OpenAI Agents SDK: agents that hand the conversation to a specialist (handoffs) or call another agent as a tool; "provider-agnostic" | MIT | no | 2026-12-15 |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | CrewAI Inc., an agent-software company | crews: teams where each agent has a role, a goal and a backstory; plus Flows for step-by-step control | MIT | no | 2026-12-15 |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | Microsoft, maker of Windows | graph-based multi-agent workflows in Python and .NET (C#), with sequential, concurrent, handoff and group collaboration patterns | MIT | no | 2026-12-15 |
| [a2aproject/a2a-python](https://github.com/a2aproject/a2a-python) | the A2A project (started by Google; hosted by the Agentic AI Foundation, a Linux Foundation group, since 2026-08-17) | the official Python SDK for A2A, an open standard for agents from different makers to talk: client and server for spec 1.0 | Apache-2.0 | no | 2026-12-14 |

MIT and Apache-2.0 both let you use, change and share the code, including at work, as long as you keep the licence notice (Apache-2.0 also has a patent clause and asks you to mark files you changed). Read each LICENSE file yourself.

## Install lines, and what each install runs (read, not run)

Install any of them in a new, empty folder outside your projects, inside a virtual environment, with a throwaway API key that has a low spending limit and no real data. Most of them call a paid model API once you use them (the A2A SDK itself calls no model, but the agents on either end usually do).

| Repo | Install line (from its README) | What that install runs |
|---|---|---|
| LangGraph | `pip install -U langgraph` | Downloads the `langgraph` package and its dependencies from PyPI into your environment. No script of its own runs at install. |
| OpenAI Agents SDK | `pip install openai-agents` (or `uv add openai-agents`) | The `openai-agents` package from PyPI. Python 3.10 or newer. Optional extras: `openai-agents[voice]`, `openai-agents[redis]`. |
| CrewAI | first the uv tool, then `uv tool install crewai` | CrewAI's README installs uv with a one-line quick installer that downloads a script from the web and runs it in your shell straight away, so it isn't copied here. Install uv from a package manager instead, as listed on uv's own installation page (https://docs.astral.sh/uv/getting-started/installation/, checked 2026-12-15), for example `pip install uv` inside your virtual environment, which downloads the `uv` package from PyPI. Then `uv tool install` puts the `crewai` command line tool on your PATH, globally, from PyPI. `crewai create crew <name>` then writes a project folder. |
| Microsoft Agent Framework | `pip install agent-framework` (Python); `dotnet add package Microsoft.Agents.AI` (.NET) | The "standard package set" from PyPI, or the NuGet package into your .NET project. Experimental modules are a separate `agent-framework-lab` install. |
| A2A Python SDK | `pip install a2a-sdk` (extras such as `"a2a-sdk[http-server]"`) | The `a2a-sdk` package from PyPI. Its README's examples clone a second repo, `a2aproject/a2a-samples`, and run a sample agent with `uv run .`, which starts a local server. |

## The catch for each (from its own pages)

- **LangGraph:** it calls itself "low-level", so you wire every step and arrow yourself; its README points people who want to "quickly build agents" to Deep Agents, a higher-level package on top.
- **OpenAI Agents SDK:** "Tracing is enabled by default", and the default exporter "exports the spans and traces to the OpenAI backend" (docs, Tracing). Turn it off with `OPENAI_AGENTS_DISABLE_TRACING=1`, `set_tracing_disabled(True)`, or per run with `RunConfig.tracing_disabled`.
- **CrewAI:** "CrewAI uses anonymous telemetry to collect usage data", such as the number of agents and tasks, the model and the agent roles; the README says prompts, task text and secrets aren't collected unless you turn on `share_crew`. Turn it off with `OTEL_SDK_DISABLED=true`.
- **Microsoft Agent Framework:** the Python quick start signs in to Microsoft Foundry, Microsoft's cloud AI service, through Azure ("Use `az login` to authenticate with Azure CLI"). Other model providers are in its samples folder. Its README also says you are "responsible for any usage and associated costs" with third-party systems.
- **A2A Python SDK:** it carries messages between agents; it doesn't plan your team, so you use it beside one of the other four. The project's own samples warn: "All data received from an external agent … should be handled as untrusted input", including its Agent Card, because crafted text there can be a prompt injection.

## A mug-shop starter for each (ideas, not run)

The invented shop has four agents: research a new mug, write its page, check it, publish it.

- **LangGraph:** four nodes, `research` → `write` → `check` → `publish`, plus one conditional edge from `check` back to `write` when the checker finds a price that doesn't match the price list. Add an `interrupt()` before `publish` so a person signs off (the series' human-in-the-loop video).
- **OpenAI Agents SDK:** a help-desk agent with two handoffs, to a returns agent (chipped or broken mugs) and an orders agent (where's my mug); or the writer agent calls the checker as a tool and gets its answer back before it finishes the page.
- **CrewAI:** three files in `agents/`: `researcher.jsonc` (role: mug researcher), `copywriter.jsonc` (role: product page writer), `editor.jsonc` (role: price and claim checker), with a sequential process in `crew.jsonc` so they take turns.
- **Microsoft Agent Framework:** a concurrent workflow where three writer agents draft three new mugs' pages at once, then one checker agent gets all three (the `concurrent_agents.py` sample's shape); or a group chat where the writer and the checker take turns until the checker is happy.
- **A2A Python SDK:** the shop's checker as an A2A client that asks the clay supplier's agent (another company's, behind an Agent Card) whether the blue glaze is dishwasher safe, and treats the answer as untrusted text: it never puts it into a prompt unchecked and never publishes it without a person's OK.

## Where these appeared earlier in the series

- The OpenAI Agents SDK's handoffs were the handoff video's subject (Part 8), and it was named in Parts 1, 5, 10, 14 and 15.
- A2A was Part 13's subject, and a2a-python was in Part 13's repo list.
- LangGraph came up in Parts 2, 9 and 10, and in most parts' repo lists.
- Microsoft Agent Framework was in the repo lists of Parts 1, 2, 5, 8, 10, 14 and 15; CrewAI in Parts 1, 2, 14 and 15.

Part 18 covers the repos that go around the team: memory, routing, tracing and evaluation.

## Left out of the video (for room)

- **Google's ADK** ([google/adk-python](https://github.com/google/adk-python), Apache-2.0, last commit 2026-12-15): "An open-source, code-first Python toolkit for building, evaluating, and deploying sophisticated AI agents". Install `pip install google-adk`.
- **The A2A samples** ([a2aproject/a2a-samples](https://github.com/a2aproject/a2a-samples), Apache-2.0, last commit 2026-11-30): example agents in Python and JavaScript; "for demonstration purposes".
- LangGraph's Deep Agents; the OpenAI Agents SDK for JavaScript ([openai/openai-agents-js](https://github.com/openai/openai-agents-js)); CrewAI Flows and the hierarchical process; Microsoft Agent Framework's Go SDK, DevUI and lab packages, and its migration guides from AutoGen and Semantic Kernel.
