# my-first-plugin

The smallest Claude Code plugin, copied from Anthropic's "Create a plugin" page (https://code.claude.com/docs/en/plugins/create, checked 2026-12-06), for Part 2 of the Claude Plugins series. Written, not run.

Save the two files with these exact paths and names:
- my-first-plugin/.claude-plugin/plugin.json (the manifest; only "name" is required)
- my-first-plugin/skills/hello/SKILL.md

Only plugin.json goes inside .claude-plugin/. In your shell, from the folder that holds my-first-plugin:
- claude plugin validate ./my-first-plugin (prints "Validation passed")
- claude --plugin-dir ./my-first-plugin, then type /my-first-plugin:hello in that session (it loads for that session only)