# Full code: How to Install GitHub Repos in Claude: Use Any Open-Source Repo (Beginners)



### before-i-install-a-repo.md
```
# Before I install a repo: a one-page checklist (checked 2026-12-20)
# Save it: copy this text from the link in the description.
# Windows: paste into Notepad, Save as, set the box called Save as type to All files, name it before-i-install-a-repo.md
# Mac: paste into TextEdit, choose Format, Make Plain Text, then save it as before-i-install-a-repo.md
# Every check comes from GitHub's and Anthropic's own docs, read on 2026-12-20. If a line here doesn't match the page, the page wins.

## 1. On the repo's GitHub page
[ ] Who makes it: a person, a company or a community group? It isn't GitHub's or Anthropic's unless the page says so.
[ ] README: what it does, how to start, what it needs (an account, a paid key, a graphics card, an operating system).
[ ] Licence, in the About box. GitHub: "without a license, the default copyright laws apply" and "no one may reproduce, distribute, or create derivative works from your work." No licence: don't use it.
[ ] Releases: the newest version and its date. When was the last change? Archived means nobody works on it any more.
[ ] Open issues: look over what people have reported, the newest first.
[ ] Security policy (SECURITY.md): in the Security and quality tab, under Reporting. Note what it says and how to report a flaw.
[ ] Ignore star, fork and download counts: a star is a bookmark, not a safety check.

## 2. What kind is it?
[ ] Plugin or skill for Claude Code: adds skills, agents, hooks or servers to Claude Code.
[ ] MCP server: connects Claude to another tool; added with one claude mcp add line.
[ ] An app that runs by itself: follow its README; Claude Code can explain each step.

## 3. Before anything runs
[ ] Claude Code in Manual mode: terminal, Shift+Tab until the bar says manual mode on; VS Code, click the mode's name under the prompt box, pick Manual.
[ ] Ask Claude what the repo does, with the install prompt from the description. It treats the repo's text as information, not instructions.
[ ] Plugin: look over hooks/hooks.json, .mcp.json and every file in bin/. Skill: any allowed-tools line. MCP server: the command it starts.
[ ] Anthropic: "A Claude Code plugin you install can execute arbitrary code on your machine with your user privileges."
[ ] Anthropic "does not security-audit or manage any MCP server."
[ ] Downloaded the folder? Accept Claude Code's trust question for it only after the checks above.
[ ] No real password or key. A spare folder and a throwaway key you can delete.

## 4. Install (a plugin)
[ ] /plugin marketplace add OWNER/REPO
[ ] /plugin install PLUGIN-NAME   (the name alone, typed out in full, opens the details pane; adding @MARKETPLACE, or picking it from the suggestion list, installs with no confirmation step)
[ ] Pick a scope: Install for you, in this repo only (local scope) is the narrowest.
[ ] It says Plugin is now active. Type / and look for /PLUGIN-NAME:SKILL-NAME.

## 4b. Install (an MCP server)
[ ] Use the line in its README if it matches Anthropic's form: claude mcp add --transport stdio NAME -- COMMAND, or --transport http NAME URL.
[ ] Check it: claude mcp list. Remove it: claude mcp remove NAME.

## 5. Afterwards
[ ] It fails: paste the exact error into Claude Code and ask why. /plugin, Errors tab, says why a plugin didn't load.
[ ] Update: /plugin, Installed tab, Update now. Plugins from other makers don't auto-update unless you turn it on.
[ ] Remove: /plugin, Installed tab, Uninstall; then /plugin marketplace remove MARKETPLACE-NAME.
[ ] Check back: is it still updated? Abandoned repos stop getting fixes.

## What you need (was this when checked, 2026-12-20)
Claude Code: a Claude subscription (Pro, Max, Ultra, Team or Enterprise), a Claude Console account, or a supported cloud provider. Prices: https://claude.com/pricing
The Claude chat app's Add from GitHub brings a repo's files into a chat; it doesn't install or run the repo on your computer.

## Sources (read 2026-12-20)
https://code.claude.com/docs/en/discover-plugins
https://code.claude.com/docs/en/plugins/security
https://code.claude.com/docs/en/permission-modes
https://code.claude.com/docs/en/security
https://code.claude.com/docs/en/mcp
https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository
https://docs.github.com/en/code-security/getting-started/adding-a-security-policy-to-your-repository
```
