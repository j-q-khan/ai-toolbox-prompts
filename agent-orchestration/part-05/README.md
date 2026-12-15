# Agent Orchestration, Part 5: Agent Orchestration Patterns

Files for the video "Agent Orchestration Patterns: Chain, Route, Parallel, Orchestrator, Checker" (The AI Toolbox).

- `shop-patterns.md`: a plan sheet for an invented small shop that sells handmade mugs. It draws the same three jobs (research a mug, write its page, check it) in each of the five shapes, says when each fits, and gives Microsoft's name beside Anthropic's. It's a plan, not a program: nothing in it runs. A person publishes.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It asks you about one job of yours, picks the simplest shape that fits, and saves one plan sheet only after you say yes. It builds no agent and runs nothing.

## The five shapes, in the sources' own words (checked 2026-12-15)

From Anthropic's "Building effective agents" (Erik Schluntz and Barry Zhang, 19 December 2024). Anthropic calls all five "workflows": "systems where LLMs and tools are orchestrated through predefined code paths".

| Our name | Anthropic's name | In the post's words | Microsoft's nearest name |
|---|---|---|---|
| Chain | Prompt chaining | "each LLM call processes the output of the previous one" | Sequential ("also known as a pipeline, prompt chaining, or linear delegation") |
| Route | Routing | "classifies an input and directs it to a specialized followup task" | Handoff ("also known as routing, triage, transfer, dispatch, or delegation") |
| Parallel | Parallelization | outputs "aggregated programmatically" | Concurrent ("also known as parallel, fan-out/fan-in, scatter-gather, or map-reduce") |
| Orchestrator | Orchestrator-workers | "a central LLM dynamically breaks down tasks, delegates them to worker LLMs, and synthesizes their results" | Magentic, nearest in our reading: a manager agent "builds a task ledger" |
| Checker loop | Evaluator-optimizer | "one LLM call generates a response while another provides evaluation and feedback in a loop" | Group chat, which covers "iterative maker-checker loops" |

The last column's first three are Microsoft's own aliases. Magentic and group chat are our matches, not Microsoft's or Anthropic's.

Both give the same advice. Anthropic: "finding the simplest solution possible, and only increasing complexity when needed". Microsoft: "Use the lowest level of complexity that reliably meets your requirements." Anthropic also says agentic systems "trade latency and cost for better task performance": every extra agent or round is more model calls you pay for.

## Five open-source repos with these patterns in code (licences checked 2026-12-15; none installed or run)

Check each before installing: who makes it, its licence, and what its install step runs.

- claude-cookbooks, `patterns/agents` (Anthropic, MIT): notebooks that are the "Reference implementation for Building Effective Agents": prompt chaining, routing, parallelization, orchestrator-workers and evaluator-optimizer. Jupyter notebooks; they call the Claude API with your own key, so read each cell first. https://github.com/anthropics/claude-cookbooks/tree/main/patterns/agents
- OpenAI Agents SDK, `examples/agent_patterns` (OpenAI, MIT): short Python examples named for the patterns, including `deterministic.py` (a chain), `routing.py`, `parallelization.py` and `llm_as_a_judge.py` (a checker loop). Install: `pip install openai-agents`. https://github.com/openai/openai-agents-python/tree/main/examples/agent_patterns
- Microsoft Agent Framework, `python/samples/03-workflows/orchestrations` (Microsoft, MIT): samples named for Microsoft's five, such as `sequential_agents.py`, `concurrent_agents.py`, `group_chat_simple_selector.py`, `handoff_simple.py` and `magentic.py`. Install: `pip install agent-framework`. https://github.com/microsoft/agent-framework/tree/main/python/samples/03-workflows/orchestrations
- LangGraph (LangChain, MIT): LangChain's library for agent graphs; its docs page "Workflows and agents" builds each of Anthropic's five as a graph. Install: `pip install -U langgraph`. https://github.com/langchain-ai/docs/blob/main/src/oss/langgraph/workflows-agents.mdx
- Agent Development Kit, ADK (Google, Apache-2.0): has `SequentialAgent`, `ParallelAgent` and `LoopAgent` for a chain, parallel runs and a loop. Install: `pip install google-adk`. https://github.com/google/adk-python

Each of these, once you run it, calls a paid model API with your own key; start with a spending limit.

The mug shop, its jobs and the example wording are ours, not defaults from any tool. Building one orchestrator in Claude Code is Part 4 of this series; routing in depth is Part 6.

Nothing here was run for the video. Not affiliated with Anthropic, Microsoft, OpenAI, Google or LangChain.
