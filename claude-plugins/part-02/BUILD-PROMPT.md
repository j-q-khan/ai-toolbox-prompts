# Claude build prompt: Claude Code Plugin Tutorial: Install One From the Official Marketplace, Then Make Your Own

Part 2 of the Claude Plugins series. Copy everything below the line into Claude Code, started in an empty scratch folder. It asks before it writes anything, writes only in that folder, and installs nothing.

---

Use this in Claude Code, in an empty scratch folder. It writes files only in that folder and installs nothing.

Goal: make a minimal Claude Code plugin with me, a manifest and one skill, test it for one session with --plugin-dir, then review it the way Anthropic's security page says. Follow Anthropic's Claude Code plugin docs (code.claude.com/docs/en/plugins/create).
Steps, in order:
1. Ask me which job the skill should do, in one sentence, and suggest a plugin name in lowercase with hyphens that doesn't start with claude-, anthropic-, anthropics- or cc-plugin-. Wait for my yes.
2. Create the-plugin-name/.claude-plugin/plugin.json with name, description, version 1.0.0 and author. Only plugin.json goes in .claude-plugin/.
3. Create the-plugin-name/skills/the-skill-name/SKILL.md with a name, a description that says what it does and when to use it, disable-model-invocation: true, and short numbered steps. No scripts, no hooks, no .mcp.json, no bin/ folder.
4. Show me both files in full and wait for my yes before writing them.
5. Tell me the two commands to run myself in my shell: claude plugin validate ./the-plugin-name, then claude --plugin-dir ./the-plugin-name, and the slash command to type in that session.
6. Review the plugin as if a stranger made it: list every component it has, say whether it has hooks, servers or bin/ files, and what each would run on my computer. It should have none.
Safety: write only inside this scratch folder; don't install, download or run anything, and don't open any file with passwords or keys.
Output: the two files, the commands to run, and the review in five lines.
