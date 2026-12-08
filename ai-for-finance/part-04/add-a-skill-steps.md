# Adding a skill or a plugin: Claude app, Cowork, Claude Code (checked 2026-12-08)

To keep a copy: paste this into Notepad and save it as add-a-skill-steps.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Every step is from Anthropic's own pages, checked 2026-12-08. Menus can move; if yours differ, follow the help page.

## Claude app: turn skills on
Skills are on the Free, Pro, Max, Ultra, Team and Enterprise plans (help page).
1. Settings, then Capabilities: turn on Code execution and file creation (in the newer Settings layout: Create and edit files).
2. Team or Enterprise: an owner opens Organization settings, Plugins and skills, the Policy tab, and turns on code execution and file creation, and Skills.
https://support.claude.com/en/articles/12512180-using-skills-in-claude

## Claude app: see, switch and upload skills
1. Customize, then Skills (claude.ai/customize/skills). Each skill has an on and off switch.
2. To upload one: put the skill folder in a ZIP file, then Customize, Skills, the + button, + Create skill, Upload a skill, and choose the ZIP.
3. Anthropic: install skills only from trusted sources, and review a less-trusted skill, including its scripts, before enabling it.

## Claude app and Cowork: add a plugin
Plugins are on all plans (help page). A plugin is a bundle of skills (and sometimes commands or connectors).
1. Customize (left sidebar; open the Cowork tab first if you see one), then Plugins, then Discover. Pick the plugin and click Add.
2. To add a marketplace from GitHub: Customize, Plugins, Add, Add marketplace, Add from a repository, then type owner/repo, for example anthropics/knowledge-work-plugins.
3. The financial-services README gives a different path, Settings, Plugins, Add plugin; this list follows the help page.
4. Anthropic: "Only install plugins from sources you trust."
https://support.claude.com/en/articles/13837440-use-plugins-in-cowork

## Claude Code: add a marketplace, then install
Type these in your terminal (or the same lines with a slash, /plugin, inside a Claude Code session):
claude plugin marketplace add anthropics/knowledge-work-plugins
claude plugin install finance@knowledge-work-plugins
claude plugin marketplace add anthropics/financial-services
claude plugin install financial-analysis@claude-for-financial-services
Anthropic: "A plugin can run hooks and MCP servers, so read the pane before you install."
https://code.claude.com/docs/en/discover-plugins

## A community skill: before you add it
1. Open its GitHub folder and look at SKILL.md and every other file, especially scripts.
2. Check the licence and the last change date.
3. Try it on invented data first, never on a client's or your employer's books.
