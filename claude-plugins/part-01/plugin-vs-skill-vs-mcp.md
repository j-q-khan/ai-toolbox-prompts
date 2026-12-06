# Plugin, skill, MCP server or connector: Anthropic's own wording, side by side

Checked 2026-12-06. Every quote below is copied from Anthropic's pages on that day; the page may have changed since, so follow the link to check. Save this file as plain text or Markdown (for example `plugin-vs-skill-vs-mcp.md`) and open it in any text editor.

## Plugin

- "A Claude Code plugin is a directory of skills, agents, hooks, MCP servers, or other components that Claude Code installs and loads as one unit." (https://code.claude.com/docs/en/plugins/overview)
- "Plugins are the packaging layer. A plugin bundles skills, hooks, subagents, and MCP servers into a single installable unit." (https://code.claude.com/docs/en/features-overview)
- "A plugin packages skills, MCP connectors, and commands and agents so you can add them to Claude as one unit." (https://claude.com/docs/plugins/overview)
- When to use one: "Use plugins when you want to reuse the same setup across multiple repositories or distribute to others via a marketplace." (features overview)

## Skill

- "a `SKILL.md` file that Claude can load when its description matches the task. The user can also run it as a command." (https://code.claude.com/docs/en/plugins/components)
- "Skills extend what Claude knows, including how to use those services effectively." (features overview)
- "skills teach it how to do a task the way you or your team does it." (https://claude.com/docs/extend/overview)
- On its own: "Skills, subagents, hooks, and MCP servers all work on their own, without a plugin." (Claude Code plugins overview)

## MCP server

- "gives Claude tools from an external system." (components page)
- "MCP connects Claude to external services." (features overview)

## Connector (the Claude app)

- "MCP connectors give Claude access to a tool or data source" (extend overview)
- "Each one is a connection to an MCP server, which the service runs so Claude can reach it." (extend overview)
- "When a plugin exists for a product you use, it bundles that product's connector with the skills that use it." (extend overview)

## The other pieces a plugin can carry (Claude Code components page)

- Subagent: "a separate assistant, with its own instructions and context window, that Claude can delegate a task to."
- Hook: "runs something automatically at a point in Claude Code's lifecycle, such as after every file edit."
- Hooks versus instructions: "An instruction like "never edit `.env`" in CLAUDE.md or a skill is a request, not a guarantee. A `PreToolUse` hook that blocks the edit is enforcement." (features overview)

## Where each part of a plugin works (https://claude.com/docs/plugins/platform-support, 2026-12-06)

| Part | Chat (web, desktop, mobile) | Cowork | Claude Code |
|---|---|---|---|
| Skills | Loads | Loads | Loads |
| Commands | Loads as a skill | Loads | Loads |
| Agents | Ignored, except with the unified Claude experience | Loads | Loads |
| Hooks | Ignored, except with the unified Claude experience | Loads | Loads |
| Remote MCP server (connector) | Works once connected | Loads | Loads |
| Local MCP server | Ignored | Loads when the session runs on your computer | Loads |

Plans: "Plugins are available to all paid plans (Pro, Max, Ultra, Team, Enterprise)." (Anthropic help centre, https://support.claude.com/en/articles/13837440-use-plugins-in-claude, fetched 2026-12-06). The Nov 20, 2026 changelog puts the single Plugins page, for skills and connectors, on Free, Pro, Max and Ultra. Check your own plan's page.
