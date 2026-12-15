Paste this into Claude Code, opened in a repo of your own. It maps the harness you already have, part by part, into one new file, harness-map-mine.md, using only what it can see in that repo and in your own Claude Code settings. It changes nothing else, installs nothing, never shows a secret, and asks before every command. Written from Anthropic's docs, checked 2026-12-15. Nothing here was run for the video.

Goal: show me my current agent harness in Claude Code, part by part, and write it into one new file, harness-map-mine.md, in this repo's root.
Steps, in order:
1. Ask me before you run any command or create any file. Don't install anything, don't use the internet, and don't use git.
2. Look only for these, and only in this repo and in ~/.claude: CLAUDE.md or .claude/CLAUDE.md, AGENTS.md, .claude/settings.json, .claude/settings.local.json, ~/.claude/settings.json, .mcp.json, .claude/agents/ and ~/.claude/agents/. Open no other file.
3. Never print or copy a value that could be secret: no environment variable values, tokens, keys, passwords or URLs with credentials in them. For MCP servers and settings, write only names and setting keys, never their values.
4. For each part, write one short row: Tools and MCP (server names only), Permissions (the permission mode if one is set, and how many allow, ask and deny rules, with the tool names they cover), Instructions (which files exist, their line counts, and whether both CLAUDE.md and AGENTS.md exist), Hooks (event names and matchers only), Subagents (file names and each one's description line), and Checks (any test or build command named in CLAUDE.md or AGENTS.md).
5. Where a part is missing, write "not set" and one sentence on what it would do, from the Claude Code docs.
6. Show me the whole file before you save it, and save it only after I say yes.
Safety: change nothing else. Don't edit, rename, move or delete any existing file. If anything is unclear, ask me first.
Output: the path of harness-map-mine.md and the rows you wrote.
