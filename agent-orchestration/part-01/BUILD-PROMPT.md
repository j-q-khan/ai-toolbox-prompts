Paste this into Claude Code or another AI assistant. It plans; it doesn't start any agents. Written from Anthropic's "How we built our multi-agent research system" (13 June 2025), Anthropic's "Building effective agents" (19 December 2024) and the OpenAI Agents SDK "Agent orchestration" docs, checked 2026-12-15. Nothing here was run for the video.

Goal: help me write an orchestration plan for one task of mine, using the team-plan.md sheet from "Agent Orchestration Explained" (the mug shop example), and tell me honestly whether one agent would be enough.
Steps, in order. Ask me before writing any file:
1. Ask me for the task in one sentence, and the folder where the plan should go. Check, read-only, that the folder exists and whether it already has a team-plan.md; if it does, stop and ask before going on, and never write over it.
2. Ask me to list the jobs inside the task. Repeat them back as a numbered list and ask me to correct it.
3. For each job, ask: does it need its own tools or its own instructions, and can it run at the same time as another job? Note the answer.
4. Tell me plainly whether one agent working down the list would do. Say yes when the jobs depend on each other at every step, need the same context, or are small. Anthropic's post says such jobs "are not a good fit for multi-agent systems today", and that multi-agent systems "use about 15× more tokens than chats". Quote those two lines; don't invent other numbers.
5. If a team makes sense, ask which style I want and explain the difference in one line each, in the OpenAI Agents SDK docs' words: agents as tools ("A manager agent keeps control of the conversation and calls specialist agents") or handoffs ("A triage agent routes the conversation to a specialist"). Default to agents as tools if I'm unsure, so one agent owns the final result.
6. Fill in team-plan.md in the sheet's order (the lines Task, Team or one agent, Style and Who checks; then the headings Why a team, The jobs, in order, Order, Before anything goes out, Cost note). Under Order, mark which steps have a fixed order ("Fixed in code") and what the model decides. Keep every line under 55 characters, and show it to me in full before saving it.
7. Save it as team-plan.md in my folder only after I say yes, exactly as I approved it.
Safety: write only that one file, in that one folder; start no agents, install nothing, run no commands other than read-only checks of the folder, and send nothing anywhere. If a step fails, stop and tell me.
Output: the saved plan, and one sentence on whether I need a team at all.
