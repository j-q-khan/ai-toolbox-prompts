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
