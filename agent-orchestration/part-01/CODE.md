# Full code: Agent Orchestration Explained: How AI Agents Work as a Team

This video's file, our own, written from the docs above (checked 2026-12-15). It's a plan sheet, not a program: nothing to run. Also in `guide/agent-orchestration-github/part-01/` with its README.md.

### team-plan.md
```
# Team plan: a new handmade mug
Example from "Agent Orchestration Explained".
The shop is invented. From the docs, 2026-12-15.

Task: add a new mug to the online shop
Team or one agent: a team
Style: agents as tools (one manager agent)
Who checks: a checker agent, then a person

## Why a team
Each job has its own instructions.
The checker isn't the agent that wrote the page.

## The jobs, in order
1. researcher: facts on the mug, with sources
2. writer: a page draft from those facts
3. checker: pass, or a list of fixes
4. manager: publish, after a person says yes

## Order
Fixed in code: 1, then 2, then 3, then 4.
Back to 2 if the checker fails it, at most twice.
The model decides: what to search, the wording.

## Before anything goes out
A person approves the page before job 4.

## Cost note
Anthropic, 13 June 2025: agents use about 4x
the tokens of a chat; multi-agent systems about 15x.
If one agent could do all four jobs in order,
try that first.
```
