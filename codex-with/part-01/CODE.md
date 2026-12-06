# Full code: Codex with Blender: Make a 3D-Printable Model with Blender MCP

Written from the makers' official docs (checked 2026-12-06), not run for this video.

### 1. config-blender.toml
```
# config-blender.toml: Codex with Blender, both add-ons (facts checked 2026-12-06)
# To keep a copy: open Codex's settings file, config.toml, in the .codex folder in your
# home folder (Windows: C:\Users\YOU\.codex\config.toml, Mac and Linux: ~/.codex/config.toml),
# paste the lines you need at the end, save, and restart Codex. The ChatGPT desktop app,
# the Codex CLI and the IDE extension all share this one file.
# Use ONE route. Route 1 is switched on; Route 2 is all comments (two blender sections clash).
# Before you start: save your Blender scene, then File, Save As a test copy, and work in that.

# Route 1: MCP for Blender by ahujasid (community add-on, GPL-3.0, PyPI 2.5.0)
# Needs uv, Blender 3.0 or newer, and the add-on switched on in Blender.
# The same server line as: codex mcp add blender -- uvx mcp-for-blender
[mcp_servers.blender]
command = "uvx"
args = ["mcp-for-blender"]
# Codex waits 10 seconds for a server by default; the first uvx run may need longer.
startup_timeout_sec = 60
# Ask before any tool that isn't marked read-only (Codex docs: the "writes" mode).
default_tools_approval_mode = "writes"
# Only these three tools: runs code, sees the viewport, sums up the scene (no generators).
enabled_tools = ["execute_blender_code", "look", "get_scene_info"]
# Telemetry off entirely; safe mode checks each script before it runs (add-on README).
env = { DISABLE_TELEMETRY = "true", BLENDER_MCP_SAFE_MODE = "1" }

# Route 2: Blender Lab's official add-on (GPL-3.0, v1.0.3, Blender 5.1 or newer)
# Its setup page has no Codex steps; these are its own settings written as Codex lines.
# First install its add-on (https://www.blender.org/lab/mcp-server), then in a terminal:
#   Windows:   cd C:\   then   git clone https://projects.blender.org/lab/blender_mcp.git
#   Mac/Linux: cd ~     then   git clone https://projects.blender.org/lab/blender_mcp.git
# To switch: put a # in front of every Route 1 line above, then remove the first # and
# space from each line below (keep only the args line for your system).
# [mcp_servers.blender]
# command = "uv"
# args = ["--directory", 'C:\blender_mcp\mcp', "run", "blender-mcp"]          # Windows
# args = ["--directory", "/Users/YOU/blender_mcp/mcp", "run", "blender-mcp"]   # Mac
# args = ["--directory", "/home/YOU/blender_mcp/mcp", "run", "blender-mcp"]    # Linux
# startup_timeout_sec = 60
# default_tools_approval_mode = "writes"
```

### 2. blender-codex-checklist.md
```
# Codex with Blender: the checklist (facts checked 2026-12-06)

To keep a copy: in any text editor, make a new file, paste this in, and save it as blender-codex-checklist.md.

## Before you start
- [ ] Codex installed (Codex CLI Install, AI Coding Agents series: https://youtu.be/GypwUYmLOsI)
- [ ] Codex's pricing page lists MCP for Plus, Pro, Business, Enterprise and API key plans (checked 2026-12-06)
- [ ] Blender installed: 3.0 or newer for MCP for Blender, 5.1 or newer for Blender Lab's add-on
- [ ] Save your scene, then File, Save As a test copy, and work only in that

## Route 1: MCP for Blender (ahujasid, community)
- [ ] Install uv. Windows: winget install --id=astral-sh.uv -e   Mac: brew install uv
      Linux: follow https://docs.astral.sh/uv/getting-started/installation/
- [ ] Open a new terminal, then: uvx mcp-for-blender install-addon
- [ ] Blender: Edit, Preferences, Add-ons, switch on Interface: MCP for Blender
- [ ] Connect Codex: codex mcp add blender -- uvx mcp-for-blender
- [ ] Desktop app instead: Settings, MCP servers, Add server, name blender, STDIO, command uvx mcp-for-blender, Save, Restart
- [ ] Optional, the Codex plugin (Blender's viewport beside the chat): see the add-on's README, "Codex plugin"

## Route 2: Blender Lab MCP (official)
- [ ] Install its add-on from https://www.blender.org/lab/mcp-server (Blender 5.1 or newer)
- [ ] git clone https://projects.blender.org/lab/blender_mcp.git  (Windows: into C:\  Mac/Linux: into your home folder)
- [ ] Use Route 2 in config-blender.toml (and switch Route 1 off)

## Make Codex ask first (config.toml, in the blender section)
- [ ] default_tools_approval_mode = "writes"   (asks before tools not marked read-only)
- [ ] env = { DISABLE_TELEMETRY = "true", BLENDER_MCP_SAFE_MODE = "1" }   (Route 1 only)
- [ ] ChatGPT: Settings, Data controls, turn off "Improve the model for everyone"
- [ ] Save config.toml and restart Codex

## Build and check
- [ ] Ask: Make a pencil cup 80 mm tall with a hexagon pattern. Walls at least 2 mm thick. Flat bottom, so it prints standing up.
- [ ] Approve the code tool when Codex asks
- [ ] Ask Codex to check its work with the look tool, then for the height and the thinnest wall in mm

## Export
- [ ] File, Export, Stl (.stl)
- [ ] Tick Selection Only; check Apply Modifiers is on
- [ ] Open the STL in your printing software and check the size and walls
      (Blender MCP for 3D Printing: https://youtu.be/rm1nOwMYN2s)

## Codex sees no Blender tools
- [ ] Blender: press N in the 3D viewport, open the MCP for Blender tab, click Start MCP Server if it isn't running
- [ ] Terminal: codex mcp list   (blender should show as enabled)
- [ ] In Codex: /mcp   (add verbose for server details)
- [ ] Restart Codex: tools arrive the next time it starts
- [ ] First start timing out? startup_timeout_sec = 60   (the default is 10)

Sources: learn.chatgpt.com (MCP; pricing), help.openai.com (data controls), github.com/ahujasid/mcp-for-blender (README), projects.blender.org/lab/blender_mcp (readme, wiki Setup), docs.blender.org (STL)
```
