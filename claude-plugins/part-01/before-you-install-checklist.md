# Before you add a Claude plugin: a short checklist

Checked 2026-12-06, from Anthropic's own pages (links below). Save this file as plain text or Markdown (for example `before-you-install-checklist.md`) and keep it next to you when you browse the Plugins page.

Why it matters, in Anthropic's words:
- "A Claude Code plugin you install can execute arbitrary code on your machine with your user privileges." (https://code.claude.com/docs/en/plugins/security)
- "Only install plugins from sources you trust." (https://support.claude.com/en/articles/13837440-use-plugins-in-claude)
- "Plugins may include local MCP servers that run on your computer with the same permissions as any other program you run." (same help-centre page)
- "Anthropic doesn't review third-party marketplaces" (https://code.claude.com/docs/en/plugins/anthropic-marketplaces)
- Anthropic reviews plugins listed in its directory ("automated validation and a security scan, and a person reviews a new listing before it goes live"), but "That review doesn't cover a plugin you add from a marketplace URL or upload yourself" (https://claude.com/docs/plugins/overview)

In the Claude app (Plugins in the sidebar, or Customize, then Plugins):
- [ ] Open the plugin's page before you select Add.
- [ ] Check where it came from: Anthropic's directory, a marketplace link you were given, or a file someone sent you. Note its Verified or Community label.
- [ ] Look at what it contains, by kind: skills, commands, connectors, agents.
- [ ] Does it carry hooks, or a server that runs on your computer? Those run code, so look harder (they load in Cowork and Claude Code).
- [ ] Does it bring a connector? It reaches that service with your account, so be sure you want Claude to have that access.
- [ ] If anything makes no sense, leave it for now.

In Claude Code (covered step by step in Part 2 of this series), Anthropic's review steps are:
- [ ] `claude plugin marketplace list` to check where the marketplace comes from.
- [ ] Read the "Will install" pane before you choose a scope.
- [ ] Open `hooks/hooks.json`, `.mcp.json` and the `bin/` folder.
- [ ] `claude --plugin-dir <dir> plugin details <name>` for a component inventory.
- [ ] Remember that auto-update can change files you already reviewed.

Not affiliated with Anthropic.
