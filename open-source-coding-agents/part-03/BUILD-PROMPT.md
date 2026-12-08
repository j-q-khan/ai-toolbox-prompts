# Claude build prompt: OpenCode Skills: Teach OpenCode Your Project, Plus the Desktop App

Part 3 of the Open-Source Coding Agents series. This has Claude (the Claude app or Claude Code, any plan) write your first OpenCode skill: it asks what job you repeat, then writes one SKILL.md file with a name and a description that says when to use it. OpenCode loads a skill from .opencode/skills/your-skill-id/SKILL.md (OpenCode's docs: "Create a skill to give an agent reusable instructions for a specific task."). Written 2026-12-08 from OpenCode's own skills docs for version 2.4.6; nothing here was run for the video. Copy everything between the two lines into Claude.

---

I use OpenCode, the open-source coding agent (version 2.4.6 or later). Help me write my first OpenCode skill: one SKILL.md file that teaches OpenCode one job I repeat.

First, ask me these questions, one message, numbered, and wait for my answers:
1. What job do I keep explaining to my coding agent (for example writing release notes, adding a test, reviewing a change)?
2. What should the agent do, step by step, when it does that job?
3. When should the skill be used: what would I type, or what would be going on, when I want it?
4. Is there anything it must never do during this job (for example change files before I say OK, touch a certain folder)?
5. Should the model be allowed to pick this skill by itself, or only when I call it with @ and the skill's name?

Then write the skill.

1. Pick a skill ID from my job: lowercase letters, digits and dashes only, 1 to 64 characters, for example release-notes. Tell me the ID first.
2. Tell me where to save the file:
   - for this code folder only: .opencode/skills/ID/SKILL.md inside my code's folder (make the folders if they aren't there)
   - for every folder: ~/.config/opencode/skills/ID/SKILL.md in my home folder
   Replace ID with the skill ID. The folder name is the ID; the name field is only a display label.
3. Write the whole SKILL.md in one code block:
   - It starts with a line of three dashes, then name: (a short display name), then description: (one or two sentences that say what the skill does AND when to use it, using the words I'd type), then, only if I said the model must not pick it by itself, disable-model-invocation: true, then another line of three dashes.
   - Below that, a heading and the steps from my answers, numbered, in plain sentences, plus my "never" rules.
   - Nothing else: no scripts, no extra files, no settings changes.
4. Check the description: if it is vague (like "helps with code"), rewrite it, because OpenCode shows the model only the skill's ID, name and description until it loads the skill.

End with two lines: how to test it (type @ and the skill ID in my OpenCode prompt), and that if a skill with the same ID exists in another skills folder, only one loads, and OpenCode's own folders win over .claude/skills and .agents/skills.

---
