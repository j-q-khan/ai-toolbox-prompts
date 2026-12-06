# Claude build prompt: Codex with Unity (Codex With, Part 2)

Paste this into Claude Code or Codex, opened in an empty test folder, with approvals on so it stops and asks before each command (Claude Code: press Shift+Tab until the status bar says manual mode on; Codex: keep its default approvals). Written from Codex's docs, the add-on's README, docs and code at v10.3.0, and Unity's docs, checked 2026-12-06. Nothing here was run for the video.

Goal: connect Codex to Unity with the community add-on MCP for Unity (by CoplayDev) in a new, empty test game, with Codex asking before tools run and the add-on's telemetry off, explaining every step to a beginner.
Rules: before every command, show me the exact command, say in one plain sentence what it does, and wait for my yes. Never run a command I haven't approved. Never pipe a script from a web address into a shell (no irm ... | iex, no curl ... | sh). Back up any settings file before changing it. Explain any new word you use (MCP, server, stdio, uv, uvx, Git, Package Manager, config.toml, telemetry).
Steps, in order:
1. Tell me which operating system this is, then check what's there: git --version, uv --version, codex --version. Explain each answer.
2. If Git is missing, point me to https://git-scm.com/downloads and wait. If uv is missing, propose the line from uv's docs: on Windows winget install --id=astral-sh.uv -e, on a Mac brew install uv; on Linux, point me to https://docs.astral.sh/uv/getting-started/installation/ and wait. After installing, tell me to open a new terminal.
3. Tell me to open Unity Hub, make a new 3D game called ball-test, and click Create. Wait for me to say it's open.
4. Back up Codex's settings file (~/.codex/config.toml; on Windows C:/Users/YOU/.codex/config.toml) if it exists, because the add-on will write to it.
5. Tell me, in Unity: Window, Package Management, Package Manager, the + button, Install package from git URL, then paste https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#v10.3.0 and click Install. When the setup window opens, click Done once Python and uv are green, and don't configure Codex in its list yet.
6. Tell me: Window, MCP for Unity, Settings, pick stdio; then in the list of apps, click Configure on the Codex row only. Wait for me to say it's done.
7. Open config.toml and show me the [mcp_servers.unityMCP] section the add-on wrote. Then show me exactly what you'll add inside it, and add it only after my yes:
   default_tools_approval_mode = "writes"
   disabled_tools = ["execute_code"]
   and the telemetry switch DISABLE_TELEMETRY = "true": if the section already has an env line (Windows adds one with SystemRoot), add it inside those braces; if not, add the line env = { DISABLE_TELEMETRY = "true" }. Never add a second env line. Explain each line in one sentence.
8. Run codex mcp list and show me the answer: the unityMCP server should be listed. Tell me to quit Codex and open it again, then type /mcp to see it, and to check the add-on's window in Unity says Connected.
9. Give me one first request to try in the test game: Make a small game in this scene: a ball I roll with the arrow keys, a goal at the far end, and a score that goes up each time the ball gets there. After every step, check Unity's messages for errors.
10. Optional: if I want Unity's own plugin for Codex (Unity 6.0 or later), propose codex plugin marketplace add Unity-Technologies/unity-agent-plugin, then codex plugin add unity@unity-agent-plugin, and tell me to check with codex plugin list.
Safety: don't install anything except Git, uv and the items above, don't sign in to anything, don't change any other section of config.toml, and don't touch files outside this test folder, the ball-test game and config.toml. If I click Configure again later, remind me it rewrites the unityMCP section, so the lines from step 7 need adding again.
Output: a short summary of what was installed, what was added to config.toml, where the backup is, and the one command to check the connection again.
