# Full code: Multi Agent Systems Explained: When One AI Agent Beats Many

The checklist from this video, written from Anthropic's engineering posts (checked 2026-11-29). It's a checklist to keep, not code to run.

### 1. one-agent-or-many-checklist.md
```
# One agent or many? A checklist (facts checked 2026-11-29)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## The words
- [ ] Agent: the model behind a chatbot, put in a loop, so it picks a tool, looks at what came back and goes again until the job's done.
- [ ] Tool: a small program the agent can ask to run, like a web search.
- [ ] Orchestrator: the main agent, which splits the job and hands out the pieces.
- [ ] Sub-agent: a helper agent that does one piece and sends back a short summary.
- [ ] Token: a small chunk of text, often part of a word. Models count their work in tokens, and you pay per token.
- [ ] Context window: everything the model can see at once. Anthropic: as it fills, "the model's ability to accurately recall information from that context decreases" (context rot).
- [ ] Dependency: one step needs another step's result before it can start.

## The three questions (ask them before you add a second agent)
- [ ] 1. Does the job split into pieces that don't need each other's results? If every step waits for the last one: one agent. Stop here.
- [ ] 2. Does each piece need the same notes, files or background as the others? If yes: one agent.
- [ ] 3. Is the job worth about 15 times the tokens of a chat? If not: one agent.
- [ ] Three yeses: a team is worth trying. Anything less: start with one agent.
- [ ] Not sure: run it with one agent first, watch where it gets stuck, and add a helper only for the part that stalls.

## What Anthropic measured (How we built our multi-agent research system, June 13, 2025)
- [ ] A team with Claude Opus 4 as the main agent and Claude Sonnet 4 helpers "outperformed single-agent Claude Opus 4 by 90.2% on our internal research eval". It's Anthropic's own internal test, with mid-2025 models.
- [ ] "agents typically use about 4× more tokens than chat interactions, and multi-agent systems use about 15× more tokens than chats." Both are measured against chats.
- [ ] "multi-agent systems require tasks where the value of the task is high enough to pay for the increased performance."

## When one agent beats many (Anthropic's words)
- [ ] Not a good fit: domains that "require all agents to share the same context or involve many dependencies between agents".
- [ ] "most coding tasks involve fewer truly parallelizable tasks than research".
- [ ] "LLM agents are not yet great at coordinating and delegating to other agents in real time."
- [ ] Before agents at all: a workflow follows steps written in advance ("predefined code paths"); an agent directs its own steps. "finding the simplest solution possible, and only increasing complexity when needed" (Building effective agents, December 19, 2024).

## When a team wins (Anthropic's words)
- [ ] "valuable tasks that involve heavy parallelization, information that exceeds single context windows, and interfacing with numerous complex tools."
- [ ] Each sub-agent works with a clean context window and hands back "a condensed, distilled summary of its work (often 1,000-2,000 tokens)" (Effective context engineering for AI agents, September 29, 2025).

## Brief every helper (Anthropic's four things)
- [ ] An objective.
- [ ] An output format.
- [ ] Guidance on the tools and sources to use.
- [ ] Clear task boundaries.
- [ ] Made-up example, one helper for Test Bakery: Objective: price per sack and delivery days for Supplier A. Output: three lines. Tools and sources: its website and two review sites. Boundary: don't look at Suppliers B or C.

## Before you build a team
- [ ] Use a throwaway API key with a spending cap, set a turn or iteration limit, and test on made-up data with no real accounts.
- [ ] Check the model maker's own price page on the day; prices change.

Sources: anthropic.com/engineering/multi-agent-research-system ; anthropic.com/research/effective-context-engineering-for-ai-agents ; anthropic.com/engineering/building-effective-agents
```
