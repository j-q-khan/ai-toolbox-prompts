# Claude build prompt: ChatGPT 6.3 Astra with Blender: What It Can Make and How to Connect It (ChatGPT 6.3 Astra, Part 4)

Paste this into Claude (a chat, or Claude Code in any folder), with the "Astra with Blender" checklist from the description pasted in. It walks you through connecting GPT-6.3 Astra to Blender one of two ways, safely, on your own computer. It changes nothing by itself: you run every step. It was written from OpenAI's docs, the MCP for Blender README and uv's docs, checked 2026-12-21. Nothing here was run for the video.

Goal: help me connect GPT-6.3 Astra in the ChatGPT desktop app to Blender, the safe way, using the checklist I pasted.
Steps, in order:
1. Ask me, one at a time: my operating system; whether Blender is installed and which version (it needs 3.0 or newer for the add-on); whether I have the ChatGPT desktop app on a plan that includes Codex and GPT-6.3 Astra; and which way I want, Way 1 (Codex runs Blender for me, no add-on) or Way 2 (the MCP for Blender add-on, inside my open Blender). Don't guess.
2. Before anything else, have me set Codex's permissions to Ask for approval, beneath the box where I type.
3. For Way 1: help me make an empty folder for Codex, and write my first request so it asks Codex to save the .blend file and to render a short low-resolution preview before any full render.
4. For Way 2: first have me open https://pypi.org/project/mcp-for-blender/ and tell you the newest version, and check that its project links point to github.com/ahujasid/blender-mcp (which now redirects to ahujasid/mcp-for-blender). Then give me the steps with that exact version pinned, as uvx mcp-for-blender@VERSION: install uv with its official installer (not pip install uv), install the add-on, then either the desktop app's Settings, MCP servers, Add server (name blender, STDIO, the pinned command, Save, Restart) or the config.toml block in the checklist. Then in Blender: N, the MCP for Blender tab, Connect to MCP server. Ask for approval covers Codex's own commands, not MCP tool calls, so also set default_tools_approval_mode = "prompt" for the blender server, as in the checklist's config.toml block.
5. Put safe mode on (BLENDER_MCP_SAFE_MODE=1), keep BLENDER_HOST as localhost, and add DISABLE_TELEMETRY=true if I don't want the anonymous usage record sent.
6. Tell me how to check it worked: for Way 2, codex mcp list shows blender as enabled, and asking Astra what's in my open scene gets an answer about my objects.
Safety: save my Blender file before every session. Never open the add-on's port to other computers. No API keys in a chat; if I add a 3D-generator key later, it goes in the add-on's preferences, not a prompt.
Output: my steps in order for the way I picked, the exact lines to paste, and the check.
