# Review a Claude Code plugin before you install it (checked 2026-12-06)

From Anthropic's "Plugin security and trust" page, https://code.claude.com/docs/en/plugins/security, in the page's own order. Save this file as `review-a-plugin.md` and tick the boxes in any text editor before each install.

Anthropic's words: "A Claude Code plugin you install can execute arbitrary code on your machine with your user privileges." and "Anthropic doesn't review third-party marketplaces" (https://code.claude.com/docs/en/plugins/anthropic-marketplaces). Anthropic reviews plugins listed in its directory, but that review "doesn't cover a plugin you add from a marketplace URL or upload yourself" (https://claude.com/docs/plugins/overview), and most of the official marketplace "comes from partners and other authors rather than from Anthropic", so review a plugin "whichever marketplace it comes from". The help centre adds: "Only install plugins from sources you trust." (https://support.claude.com/en/articles/13837440-use-plugins-in-claude)

- [ ] **1. Where is it from?** In your shell, run `claude plugin marketplace list` and check the source each marketplace was added from (a GitHub repo, a git URL or a folder).
- [ ] **2. What does it add?** In a session, run `/plugin`, open the plugin, and look at **Will install**: its commands, agents, skills, hooks, and MCP and LSP servers. "Components will be discovered at installation" means the list isn't known yet, so do step 3.
- [ ] **3. What will it run?** Will install shows that a hook exists, not what it runs. Open the plugin's folder (Open homepage or View on GitHub in the details pane, or the marketplace repo) and look through:
  - [ ] `hooks/hooks.json`: the command each hook runs
  - [ ] `.mcp.json`: each server's command or URL
  - [ ] `bin/`: every file in it
- [ ] **4. List everything.** Clone the repo, then run `claude --plugin-dir ./the-plugin-folder plugin details the-plugin-name` for a "Component inventory" without starting a session.
- [ ] **5. Later updates.** If auto-update is on for that marketplace, "the files you reviewed can change on disk". It's on by default for Anthropic's official marketplaces (except `knowledge-work-plugins` and `first-party-plugins`) and for marketplaces added from claude.ai, and off for community, third-party and local ones; turn it off on the Marketplaces tab in `/plugin` if you'd like to re-check each new version.
- [ ] **6. Removing it.** `claude plugin uninstall the-plugin-name --scope user` (or the scope you used), then restart any open sessions. Its cached files stay under `~/.claude/plugins/cache/` for 14 days.

Why it matters: "Claude Code's permission rules and sandbox cover the tool calls Claude makes, not the code a plugin runs by itself", and "command hooks and monitors are shell commands that run with your full user permissions." (security page, 2026-12-06)
