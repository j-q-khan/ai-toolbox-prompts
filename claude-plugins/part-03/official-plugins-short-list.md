# Official Claude Code plugins worth installing first (checked 2026-12-06)
# Save it: copy this text from the link in the description.
# Windows: paste into Notepad, Save as, set the box called Save as type to All files, name it official-plugins-short-list.md
# Mac: paste into TextEdit, choose Format, Make Plain Text, then save it as official-plugins-short-list.md
# Every name and description comes from the official marketplace's own files,
# github.com/anthropics/claude-plugins-official, and every maker from the author in its
# marketplace entry or its own plugin.json, read on 2026-12-06. The catalogue changes often.
# Each install line is typed inside a Claude Code session: it opens the plugin's details
# (with a Will install list) so you can check it and choose a scope before anything is added.

## Made by Anthropic

### code-review (Anthropic)
- Their description: "Automated code review for pull requests using multiple specialized agents with confidence-based scoring to filter false positives"
- What it carries: commands only (no hooks, no MCP server), checked 2026-12-06
- Install: /plugin install code-review@claude-plugins-official

### commit-commands (Anthropic)
- Their description: "Commands for git commit workflows including commit, push, and PR creation"
- What it carries: commands only (no hooks, no MCP server), checked 2026-12-06
- Install: /plugin install commit-commands@claude-plugins-official

### frontend-design (Anthropic)
- Their description: "Create distinctive, production-grade frontend interfaces with high design quality. Generates creative, polished code that avoids generic AI aesthetics."
- What it carries: one skill (no hooks, no MCP server), checked 2026-12-06
- Install: /plugin install frontend-design@claude-plugins-official

### plugin-dev (Anthropic), if you want to build your own
- Their description: "Comprehensive toolkit for developing Claude Code plugins. Includes 7 expert skills covering hooks, MCP integration, commands, agents, and best practices. AI-assisted plugin creation and validation."
- What it carries: skills, commands and agents, checked 2026-12-06
- Install: /plugin install plugin-dev@claude-plugins-official

## Made by partners (install only if you use their tool)

### figma (Figma)
- Their description: "Figma design platform integration. Access design files, extract component information, read design tokens, and translate designs into code. Bridge the gap between design and development workflows."
- Source: github.com/figma/mcp-server-guide (Figma's own repo)
- Install: /plugin install figma@claude-plugins-official

### playwright (Microsoft)
- Their description: "Browser automation and end-to-end testing MCP server by Microsoft. Enables Claude to interact with web pages, take screenshots, fill forms, click elements, and perform automated browser testing workflows."
- What it carries: one .mcp.json that runs npx @playwright/mcp@latest, a program on your computer that fetches its newest version when it starts, checked 2026-12-06
- Install: /plugin install playwright@claude-plugins-official

## Before any install (Anthropic's words)
# "A Claude Code plugin you install can execute arbitrary code on your machine with your user privileges."
#   code.claude.com/docs/en/plugins/security
# "Most of what it lists comes from partners and other authors rather than from Anthropic"
#   code.claude.com/docs/en/plugins/anthropic-marketplaces
# "An enabled plugin is part of every session, not only the sessions where you use it."
#   code.claude.com/docs/en/plugins/overview
# The full review steps are in Part 2's review-a-plugin.md.
