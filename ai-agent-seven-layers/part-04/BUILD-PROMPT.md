Paste this into Claude Code, started inside your weekly-report folder. It builds Layer 4 of "AI Agent for Beginners: The 7 Layers" (Yarchi's 7 layers), on made-up sample data. Written from our test run of 24 December 2026 and Claude Code's memory docs.
Goal: a MEMORY.md notebook beside CLAUDE.md, and a Memory section at the end of CLAUDE.md that tells the agent to check MEMORY.md before every task and add one-line notes after it.
Steps, in order. Ask me before creating or changing any file:
1. Check, look-only, that CLAUDE.md, data/sales.csv and .claude/settings.json are in this folder, and that settings.json has the allow rule Edit(./MEMORY.md). If any is missing, stop and tell me to finish Layers 1 to 3 first.
2. If CLAUDE.md already has a section headed "## Memory", show it to me and change nothing. Otherwise add exactly the memory block below to the very end of CLAUDE.md, after one blank line, and change no other line of the file.
3. If MEMORY.md already exists, show it to me and leave it as it is. Otherwise create MEMORY.md with exactly this one line: # Notes for the weekly report agent
4. Show me the end of CLAUDE.md and the whole of MEMORY.md, then tell me the next two things to type: Run the weekly sales report for the week of 14 December 2026. Then, when it asks to send, say not yet and type: The head of sales wants revenue rounded to the nearest hundred dollars in future reports. Add that to MEMORY.md.
The memory block (from Yarchi's article): the heading line ## Memory, then one blank line, then these lines exactly:
Before starting any task:
1. Read MEMORY.md. Follow every rule in it.
After finishing any task:
2. Add to MEMORY.md only what will matter next time:
a decision and why, a correction from a human,
a new preference, a step that failed and the fix.
3. Keep each note to one line. Delete notes that are wrong.
Never store passwords, keys or personal data in MEMORY.md.
Safety: work only inside this folder; change no file but CLAUDE.md (only the added block) and MEMORY.md; never change SOP.md, data/sales.csv or .claude/settings.json; put no passwords, keys or real names in any file; use no real company data; install nothing, connect no MCP server, run no other program, send nothing and open no website. If a step fails, stop and tell me.
Output: the Memory section at the end of CLAUDE.md, MEMORY.md with its heading, and the two lines to type next.
