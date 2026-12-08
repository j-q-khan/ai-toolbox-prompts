# Full code: OpenCode Skills: Teach OpenCode Your Project, Plus the Desktop App

This video's files, written 2026-12-08 from OpenCode's own skills docs, README and website for version 2.4.6, not run. The copyable files in `guide/open-source-coding-agents-github/part-03/` match these blocks byte for byte (SKILL.md is in CODE.md), and `BUILD-PROMPT.md` carries the build prompt above. Save the SKILL.md block as .opencode/skills/release-notes/SKILL.md inside your code's folder, and the cheat sheet as opencode-skills-cheatsheet.md, in any text editor.

### SKILL.md
```
---
name: Release notes
description: Write release notes from the changes since the last release. Use when I ask for release notes or a summary of what changed.
---

# Release notes

1. List the changes since the last release tag.
2. Group them under Added, Changed and Fixed.
3. Write one plain sentence per change, for someone who uses the app, not someone who builds it.
4. Show me the draft and wait for my OK before saving any file.
```

### opencode-skills-cheatsheet.md
```
# OpenCode skills and OpenCode Desktop: cheat sheet (checked 2026-12-08)

OpenCode is an open-source coding agent (MIT licence, by Anomaly) that runs in your terminal or its desktop app.
Everything below is from OpenCode's own docs, README and website for version 2.4.6 (released 2026-12-08).
Nothing here was installed or run for the video. Save this file as opencode-skills-cheatsheet.md in any text editor.
Folder names and fields can change between versions: check https://opencode.ai/docs/skills for your copy.

## 1. What a skill is (https://opencode.ai/docs/skills)
- "Create a skill to give an agent reusable instructions for a specific task. Put a SKILL.md file in .opencode/skills/[skill-id] and describe when to use it in description."
- At each model step, OpenCode lists the permitted skills that have a description: "The list includes only the ID, name, and description, not the full Markdown body."
- The model loads a skill by calling the skill tool with its ID; OpenCode then adds the skill's Markdown body (without frontmatter) to the conversation.
- Load one yourself: type @skill-id in your prompt (for example @release-notes).
- Supporting files (scripts/, references/ beside SKILL.md) "are not loaded automatically". The agent opens them when the skill tells it to.

## 2. Make one
- [ ] In your code's folder, make .opencode/skills/release-notes/ (the folder name is the skill's ID).
- [ ] Put a file named exactly SKILL.md in it.
- [ ] At the top, between two lines of three dashes (the frontmatter): name and description.
- [ ] Below, the steps in plain sentences.
- [ ] Test it: type @release-notes in your OpenCode prompt.
- A flat file works too: skills/release-notes.md at the root of a skills folder has the same ID.

## 3. Frontmatter fields
| Field | What it does |
|---|---|
| name | Display name; defaults to the path-derived ID. "only a display label" |
| description | "Summary used to show the skill to the model". Without one, the skill is not advertised. |
| disable-model-invocation: true | Hides it from the model's list; you can still load it with @skill-id |
| metadata: opencode/autoinvoke: false | Same effect; wins if both are set |

- IDs come from the file path, are exact and case-sensitive. The docs recommend lowercase kebab-case, 1 to 64 characters, matching the folder name ("V2 currently does not enforce this pattern").
- The common mistake: a vague description ("helps with code"). Say what the skill does and when to use it.

## 4. Where OpenCode looks
| Scope | Folders |
|---|---|
| Global | ~/.config/opencode/skills |
| Global compatibility | ~/.claude/skills, ~/.agents/skills |
| Project | .opencode/skills |
| Project compatibility | .claude/skills, .agents/skills |

- Project folders are searched "from the current directory to the filesystem root", at every level.
- So your Claude Code skills in ~/.claude/skills or .claude/skills show up in OpenCode with no copying.
- Search stops six folders below a source root; hidden folders and node_modules are skipped.
- More sources: a "skills" array in opencode.json or opencode.jsonc (local paths or https:// catalogs).

## 5. Same name in two places: which one loads
Later sources win on the same ID. Order, lowest to highest:
1. Built-in skills
2. .claude/skills (global first, then from the farthest parent folder toward the current one)
3. .agents/skills (same order)
4. ~/.config/opencode/skills
5. Project .opencode/skills (farthest parent first)
6. Explicit "skills" entries in your config
So OpenCode's own folders win over the Claude Code and .agents ones. "Avoid duplicate IDs unless you intend to override an earlier skill."

## 6. Make a skill ask first (permissions)
In opencode.jsonc (rules run in order; the last match wins):

    {
      "permissions": [
        { "action": "skill", "resource": "*", "effect": "allow" },
        { "action": "skill", "resource": "release-notes", "effect": "ask" }
      ]
    }

- allow: advertised and loaded without approval. ask: advertised, asks before loading. deny: hidden and refused.
- Put the same rules under agents.[agent-id].permissions to apply them to one agent only.

## 7. Skills from other people
A skill is instructions your agent follows. Before adding someone else's, check who made it, open every file in its folder, and look for scripts it runs. Community skills are not OpenCode's own.

## 8. OpenCode Desktop (checked 2026-12-08)
- What it adds, from the website (https://opencode.ai/product): "Sessions, tabs, diffs, built-in browser, and extensions on macOS, Windows and Linux." Home page: "Start multiple agents in parallel on the same project".
- Downloads listed on https://opencode.ai/product: macOS (Apple Silicon, Intel), Windows (x64, ARM64), Linux (.deb, .rpm, AppImage; x64 and ARM64).
- Mac with Homebrew (README): brew install --cask opencode-desktop
- Status: OpenCode's README (https://github.com/anomalyco/opencode) still heads it "Desktop App (BETA)"; the website and install docs give no beta label.
- It is built with Electron and ships the OpenCode command-line tool inside the app (packages/desktop/README.md).
- Install OpenCode itself, connect a model and set it to ask first: our OpenCode tutorial, https://youtu.be/LJAgoGePsPk
```
