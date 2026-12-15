# Full code: Agent Orchestration Patterns: Chain, Route, Parallel, Orchestrator, Checker

This video's file, our own, written from the two sources above (checked 2026-12-15). It's a plan sheet, not a program: nothing in it runs. Copy it as a starting point for your own job.

### shop-patterns.md
```
# The mug shop in five shapes (example, not run)
From "Agent Orchestration Patterns". The shop is invented.
Jobs: research a mug, write its page, check it.
A person publishes.

1. Chain (prompt chaining; Microsoft: sequential)
   Research, then Write, then Check, in order.
   Use when the steps never change.
2. Route (routing; Microsoft lists it under handoff)
   A first step sorts what comes in: a new mug
   goes to the writer, a complaint to support.
   Use when jobs come in different kinds.
3. Parallel (parallelization; Microsoft: concurrent)
   Three checkers at once: price, spelling, claims.
   Plain code merges their lists. 3 calls, not 1.
4. Orchestrator (orchestrator-workers; Microsoft's
   magentic is the nearest, in our reading)
   A model decides how many research jobs a new
   range needs, hands them out, merges the results.
   Use when you can't say the pieces in advance.
5. Checker loop (evaluator-optimizer; Microsoft's
   group chat covers maker-checker loops)
   Writer drafts, checker sends notes, writer redoes.
   Cap: 2 rounds. Each round is 2 more model calls.

Start with 1. Add a shape only when a step needs it.
```
