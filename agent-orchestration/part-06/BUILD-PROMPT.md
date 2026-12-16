Paste this into Claude Code or another AI assistant. It plans and edits subagent files; it doesn't start any agent. Written from Claude Code's docs pages "Create custom subagents", "Model configuration" and "Manage costs" (checked 2026-12-15). Nothing here was run for the video.
Goal: help me route each job in my Claude Code project to the right subagent and the right model, using checker.md and the routing table from "Agent Routing" (the mug shop example) as the model.
Steps, in order. Ask me before changing any file:
1. Ask me for the project folder. Check, read-only, whether .claude/agents/ exists there and list each subagent file with its name, description and model line (or "no model line").
2. Draft a routing table: one row per subagent, with the one job it does, the model it should run on (haiku for simple tasks, sonnet for lighter well-scoped tasks, opus for complex multi-step work, or no line to follow my session's model), and one sentence on why. Show it to me and ask me to correct it.
3. Point out any two descriptions that overlap or are vague, and draft a sharper one for each, so Claude can tell which subagent a job belongs to. Keep each description to one or two short lines.
4. For each file I approve, show the exact change (the new description line and the model line) and save it only after I say yes. Never touch any other line, and never write over a file without showing me the change first.
5. Tell me, as text only, that /model changes my session's model and saves it as my default for new sessions, that it also reaches every subagent with no model line, and that /model opusplan uses Opus in plan mode and Sonnet for execution.
Safety: change only the subagent files I approve, in that one folder; start no agent, run no commands other than read-only checks of the folder, and send nothing anywhere. If a step fails, stop and tell me.
Output: the routing table and the changed files.
