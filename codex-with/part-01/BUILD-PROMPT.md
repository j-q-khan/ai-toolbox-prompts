# Claude build prompt: Codex with Blender (Codex With, Part 1)

Paste this into Claude Code or Codex, opened in an empty test folder, with approvals on so it stops and asks before each command (Claude Code: press Shift+Tab until the status bar says manual mode on; Codex: keep its default approvals). Written from Codex's docs, the add-on's README and Blender's manual, checked 2026-12-06. Nothing here was run for the video.

Goal: connect Codex to Blender with the community add-on MCP for Blender (by ahujasid) on a test copy of a Blender scene, with Codex asking before tools run, telemetry off and safe mode on, explaining every step to a beginner.
Rules: before every command, show me the exact command, say in one plain sentence what it does, and wait for my yes. Never run a command I haven't approved. Never pipe a script from a web address into a shell (no irm ... | iex, no curl ... | sh). Back up any settings file before changing it. Explain any new word you use (uv, uvx, MCP, server, add-on, config.toml, telemetry).
Steps, in order:
1. Tell me which operating system this is, then check what's there: uv --version, codex --version, and whether Blender is installed. Explain each answer.
2. If uv is missing, propose the line from the add-on's README: on Windows winget install --id=astral-sh.uv -e, on a Mac brew install uv. On Linux, don't install it: point me to https://docs.astral.sh/uv/getting-started/installation/ and wait. After installing, tell me to open a new terminal.
3. Propose uvx mcp-for-blender install-addon, which copies the add-on into Blender's add-ons folder. Then tell me to open Blender, go to Edit, Preferences, Add-ons, switch on Interface: MCP for Blender, press N in the 3D viewport, open the MCP for Blender tab and check the server is running. Wait for me to say it is.
4. Tell me to save my scene, then use File, Save As to save a test copy under a new name, and to work only in that copy.
5. Back up Codex's settings file (~/.codex/config.toml; on Windows C:/Users/YOU/.codex/config.toml) if it exists. Then show me exactly what you'll add, and add it only after my yes:
   [mcp_servers.blender]
   command = "uvx"
   args = ["mcp-for-blender"]
   startup_timeout_sec = 60
   default_tools_approval_mode = "writes"
   enabled_tools = ["execute_blender_code", "look", "get_scene_info"]
   env = { DISABLE_TELEMETRY = "true", BLENDER_MCP_SAFE_MODE = "1" }
   If a [mcp_servers.blender] section already exists, don't add a second one: show me the old and new versions side by side and ask which to keep. Explain each line in one sentence.
6. Run codex mcp list and show me the answer: the blender server should show as enabled. Tell me to restart Codex, because the tools arrive the next time it starts.
7. Tell me to type /mcp in Codex to see the blender server, and give me one first request to try on the test copy: Make a pencil cup 80 mm tall with a hexagon pattern, walls at least 2 mm thick, flat bottom.
8. Explain how to export the result: File, Export, Stl (.stl), tick Selection Only, check Apply Modifiers is on.
Safety: don't install anything except uv and the add-on above, don't sign in to anything, don't change any other section of config.toml, and don't touch files outside this test folder, the add-on's folder and config.toml.
Output: a short summary of what was installed, what was added to config.toml, where the backup is, and the one command to check the connection again.
