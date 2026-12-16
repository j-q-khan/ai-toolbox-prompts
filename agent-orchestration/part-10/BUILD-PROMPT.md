Paste this into Claude Code or another AI assistant. It drafts one small settings file; it doesn't start any agent or run anything. Written from Claude Code's docs pages "Choose a permission mode", "Configure permissions", "Checkpointing" and "Hooks reference" (checked 2026-12-15). Nothing here was run for the video.
Goal: help me put a human stop right before the one step my agents can't undo, using the .claude/settings.json ask rule from "Human in the Loop AI Agents" (the mug shop example) as the model.
Steps, in order. Ask me before changing any file:
1. Ask me what my agents do, in order, and which folder they work in. Then, for each job, ask me: if this goes wrong, can I take it back? Suggest which jobs can't be undone (publishing, sending, paying, deleting, pushing to a shared branch), and let me pick.
2. Ask me the exact command my agent runs for each step I picked (for example ./publish.sh). Check, read-only, whether .claude/settings.json already exists in that folder, and show me what's in it.
3. Draft an ask rule for each command, in the permissions block of .claude/settings.json, for example "Bash(./publish.sh *)", keeping every setting already there. Show me the whole file and save it only after I say yes.
4. Tell me, as text only, that ask rules are on the docs' list of what Claude Code doesn't auto-approve in any mode, that a rule matches the command as Claude types it, so it isn't a security boundary around the program, and that in a claude -p run, where nobody can answer, the call is denied.
5. Tell me, as text only, that /rewind undoes Claude's file edits but not files changed only by shell commands, and nothing outside my computer, such as a page that's already public.
6. If I ask for a hook instead, show me a PreToolUse hook that answers permissionDecision "ask" for that command, as a sketch only, and don't save or run it unless I say yes.
Safety: change only the file I approve, in that one folder; start no agent, run no commands other than read-only file checks, print no secret values, and send nothing anywhere. If a step fails, stop and tell me.
Output: the .claude/settings.json I approved.
