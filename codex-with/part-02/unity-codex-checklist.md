# Codex with Unity: the checklist (facts checked 2026-12-06)

To keep a copy: in any text editor, make a new file, paste this in, and save it as unity-codex-checklist.md.

## Before you start
- [ ] Codex installed (Codex CLI Install, AI Coding Agents series: https://youtu.be/GypwUYmLOsI)
- [ ] Codex's pricing page lists MCP for Plus, Pro, Business, Enterprise and API key plans (checked 2026-12-06)
- [ ] Unity 2021.3 LTS to 6.x (Unity's own Codex plugin needs 6.0 or later)
- [ ] Git installed: https://git-scm.com/downloads
- [ ] Unity Hub: New project, 3D, name it ball-test, Create project (a test game, not your real one)

## Install the add-on
- [ ] Unity: Window, Package Management, Package Manager, +, Install package from git URL
- [ ] Paste: https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#v10.3.0
- [ ] Setup window: Python and uv green (it guides you if not), then Done
- [ ] Don't configure Codex in its first list yet

## Connect Codex
- [ ] Window, MCP for Unity, Settings: pick stdio
- [ ] Configure on the Codex row only
- [ ] config.toml, in [mcp_servers.unityMCP]: add default_tools_approval_mode = "writes"
- [ ] Telemetry off: DISABLE_TELEMETRY = "true" inside the env braces (or env = { DISABLE_TELEMETRY = "true" } if there's no env line)
- [ ] Bonus: disabled_tools = ["execute_code"]
- [ ] ChatGPT: Settings, Data controls, turn off "Improve the model for everyone"
- [ ] Save, quit Codex and open it again, type /mcp: unityMCP should be listed
- [ ] The add-on's window in Unity says Connected

## Build the game
- [ ] Desktop app: choose the ball-test folder. Terminal: cd ball-test, then codex
- [ ] Ask: Make a small game in this scene: a ball I roll with the arrow keys, a goal at the far end, and a score that goes up each time the ball gets there. After every step, check Unity's messages for errors.
- [ ] Approve each Unity tool when Codex asks
- [ ] Press Play, roll the ball into the goal, watch the score

## Unity's own plugin for Codex (optional, Unity 6.0 or later)
- [ ] Desktop app: Plugins tab, search Unity, Install plugin (+)
- [ ] Or: codex plugin marketplace add Unity-Technologies/unity-agent-plugin
      then: codex plugin add unity@unity-agent-plugin
- [ ] Check: type /unity: in Codex, or codex plugin list

## Codex sees no Unity tools
- [ ] Settings shows stdio? If HTTP, pick stdio and click Configure on the Codex row again
- [ ] Configure rewrites the unityMCP section: add the ADD lines again
- [ ] Package link ends #v10.3.0, not the README's older #v10.0.0
- [ ] Quit Codex and open it again; type /mcp, or codex mcp list in a terminal (add verbose to /mcp for details)
- [ ] First start failing? Keep startup_timeout_sec = 60 (Codex's default is 10)

Sources: learn.chatgpt.com (MCP; pricing), help.openai.com (data controls), github.com/CoplayDev/unity-mcp (README, code, issue 1193), coplaydev.github.io/unity-mcp (install, transports, tools), docs.unity.com (Unity's plugin for Codex, Unity CLI), docs.unity3d.com (Package Manager)
