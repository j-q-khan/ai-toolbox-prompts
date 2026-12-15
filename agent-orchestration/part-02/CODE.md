# Full code: Graph Engineering Explained: What Comes After Loop Engineering

This video's file, our own, written from the docs above (checked 2026-12-15). It's a graph sheet, not a program: nothing to run. Also in `guide/agent-orchestration-github/part-02/` with its README.md.

### shop-graph.md
```
# Graph: a new handmade mug
Example from "Graph Engineering Explained".
The shop is invented. From the docs, 2026-12-15.

Task: add a new mug to the online shop
Graph or list: a graph (check can send it back)

## Boxes (nodes)
research: agent, finds facts on the mug
write: agent, drafts the page from the facts
check: agent, passes the page or lists fixes
publish: plain code, after a person says yes

## Arrows (edges)
research → write
write → check
check → publish, if it passes
check → write, if it fails, 2 tries at most

## Limits
If check fails after 2 trips back: ask a person.

## Cost note
Every trip back from check to write is
another full agent run, and you pay for it.
If every step runs once, in order, a plain
numbered list is enough: no graph needed.
```
