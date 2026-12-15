Paste this into Claude Code or another AI assistant. It plans; it doesn't build or start any agents. Written from LangChain's "3 Years of Graph Engineering with LangGraph" (22 July 2026) and Google Cloud's "Graph Workflows in ADK" (30 September 2026), checked 2026-12-15. Nothing here was run for the video.

Goal: help me draw one task of mine as a graph (boxes for the steps, arrows for what runs next and when to go back), using the shop-graph.md sheet from "Graph Engineering Explained" (the mug shop example), and tell me honestly whether a plain list would do.
Steps, in order. Ask me before writing any file:
1. Ask me for the task in one sentence, and the folder where the graph file should go. Check, read-only, that the folder exists and whether it already has a shop-graph.md or my-graph.md; if it does, stop and ask before going on, and never write over it.
2. Ask me to list the steps inside the task. Repeat them back as a numbered list and ask me to correct it.
3. For each step, ask whether plain code could do it or it needs an agent's judgement. Default to plain code when I'm unsure. Google's post calls graph engineering "deciding where code, models, or people control the next step"; quote that line, don't invent others.
4. Ask which step comes after each one, and whether any step should send the work back to an earlier one when it fails. For every way back, ask me for a limit (how many tries at most) and the step that runs when the limit is reached. Never leave a way back without a limit.
5. Tell me plainly if every step runs once, in a fixed order, with no way back and no choice of path: then a numbered list is enough and I don't need a graph.
6. Fill in my-graph.md in the sheet's order (the lines Task and Graph or list; then the headings Boxes (nodes), Arrows (edges), Limits and Cost note). Write each arrow as "from → to", with "if …" when it only runs on a pass or a fail. Keep every line under 55 characters, and show it to me in full before saving it.
7. Save it as my-graph.md in my folder only after I say yes, exactly as I approved it.
Safety: write only that one file, in that one folder; build nothing, install nothing, start no agents, run no commands other than read-only checks of the folder, and send nothing anywhere. If a step fails, stop and tell me.
Output: the saved graph file, and one sentence on whether I need a graph at all.
