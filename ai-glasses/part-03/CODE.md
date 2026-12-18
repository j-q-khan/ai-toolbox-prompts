# Full code: AI Glasses Vibe Coding: What People Build With Claude Code



### ai-glasses-claude-projects.md
```
# AI glasses and Claude Code: the projects in this video (checked 2026-12-18)

- Every line comes from the project's own GitHub page or the maker's own page, read as text on 2026-12-18.
- We haven't installed or run any of these, and we don't own any glasses.
- Projects change. If a line here doesn't match the page, the page wins.

## Official, from the glasses makers
- Everything EvenHub, Even Realities, MIT. Claude Code plugin with "15 AI-assisted skills" for Even G2 apps (start, test in the simulator, send to Even Hub). https://github.com/even-realities/everything-evenhub
- meta-wearables-webapp, Meta, BSD-3-Clause. AI toolkit for Meta Ray-Ban Display web apps, with plugins for Claude Code, Codex and Cursor. https://github.com/meta/meta-wearables-webapp
- Terminal Mode, Even Realities. Your coding agent's sessions on the G2; install Even Terminal on your computer, turn on Terminal Mode in Settings in the Even Realities app, scan the code. https://www.evenrealities.com/terminal

## Community projects (each its maker's own, not Even's or Meta's)
| Project | Maker | Glasses | What it does (its own words, shortened) | Licence | Watch for |
|---|---|---|---|---|---|
| Claude Code G2 | Saam Siavoshian | Even G2 | "Tap the temple, speak your coding task, and watch Claude stream the result" | MIT | Skips Claude's permission checks by default; needs macOS and an OpenAI key for speech-to-text |
| cc-g2 | wmoto-ai | Even G2 | approve or deny Claude Code, Codex CLI and Copilot CLI permission requests; voice comments | MIT | "intended for trusted networks, not public internet deployment" |
| tmuxor | liyiyuian | Even G2 | "Voice-controlled Even G2 glasses app for your tmux Claude Code fleet" | MIT | |
| VisionClaude | mrdulasolutions | Ray-Ban Meta (or iPhone) | camera and voice to your Claude Code session | MIT | Original no longer builds against Meta's current SDK (per the fixed version) |
| visionclaude-glasses | nathanbolda | Ray-Ban Meta | "A fixed, updated VisionClaude that works with Meta's current SDK" | MIT | Camera captures people around you |
| claude-glasses | kurbaitaev | Ray-Ban Meta (or iPhone) | "Claude sees through your Ray-Ban Meta glasses and answers in your ear. Based on VisionClaude" | MIT | Camera captures people around you |
| Claude Code Display | bruno1308 | Meta Ray-Ban Display + Android phone | "Control Claude Code on your PC, hands-free" | MIT | Needs Developer Mode in the Meta AI app |

## Before you install any of them
1. Check its page: who made it, its licence, when it last changed.
2. Search its README for "bypassPermissions" or "dangerously-skip-permissions". If it's there, limit Claude to folders you trust.
3. If it uses the camera: Meta says "The capture LED has no off switch." Tell people before you start.
4. Skip anything that identifies people by face.
5. Use the check-first build prompt in this folder.
```
