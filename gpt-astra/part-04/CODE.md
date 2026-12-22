# Full code: ChatGPT 6.3 Astra with Blender: What It Can Make and How to Connect It

The checklist the build prompt works from. Written from OpenAI's docs, the MCP for Blender README (2.7.0) and uv's docs, checked 2026-12-21. Nothing here was run for this video.

### astra-with-blender-checklist.md
```
# Astra with Blender: a checklist for both ways (facts checked 2026-12-21)

GPT-6.3 Astra is OpenAI's model in ChatGPT and Codex. Blender is the free, open-source 3D program.
There is no official OpenAI-Blender link. Way 2 uses a community add-on, not OpenAI's or the Blender Foundation's.
Nothing here was run for the video; every step is from the docs named.

## Before either way
- [ ] ChatGPT desktop app, on a plan with Codex and GPT-6.3 Astra (rolling out to eligible Plus, Pro, Business, Enterprise and Edu accounts when checked).
- [ ] Blender installed (3.0 or newer for the add-on).
- [ ] In Codex, beneath the box where you type: permissions set to "Ask for approval".
      This covers Codex's own commands. MCP tool calls (way 2) have their own setting, below.
      OpenAI docs: Codex starts on "Approve for me" if you haven't chosen.
      OpenAI system card: when permission was required, GPT-6.3 Astra was more likely to proceed without asking.
- [ ] Save any Blender file you care about.

## Way 1: Codex runs Blender for you (no add-on)
- [ ] Open Codex in the ChatGPT desktop app and choose GPT-6.3 Astra.
- [ ] Give it an empty folder.
- [ ] In your request, ask it to save the .blend file (it only makes a model file when its code saves one).
- [ ] Ask for a short low-resolution preview before a full render.
      This is how the blenderai.org Season 3 benchmark ran: Codex, an empty folder, headless Blender.

## Way 2: MCP for Blender, inside your open Blender
Repo: https://github.com/ahujasid/mcp-for-blender (GPL-3.0-or-later; "Not affiliated with the official Blender Foundation.")
- [ ] Repo check. The repo has no tags or releases, so check the package page instead:
      https://pypi.org/project/mcp-for-blender/ links back to the repo (by its old name,
      github.com/ahujasid/blender-mcp, which redirects). Note the newest version.
      2.7.0 was the newest on 2026-12-21; 5 releases came out Dec 15-21.
- [ ] Install uv with its official installer (not "pip install uv").
- [ ] Install the add-on, pinned:
      uvx mcp-for-blender@2.7.0 install-addon
      Then in Blender: Edit > Preferences > Add-ons, enable "Interface: MCP for Blender".
- [ ] Add the server in the ChatGPT desktop app:
      Settings > MCP servers > Add server
      Name: blender   Type: STDIO   Command: uvx mcp-for-blender@2.7.0
      Save, then Restart.
      Or put this in ~/.codex/config.toml (the desktop app, Codex CLI and IDE extension share it).
      This block is our combination of settings the README documents separately:

      [mcp_servers.blender]
      command = "uvx"
      args = ["mcp-for-blender@2.7.0"]
      default_tools_approval_mode = "prompt"
      env = { BLENDER_HOST = "localhost", BLENDER_MCP_SAFE_MODE = "1", DISABLE_TELEMETRY = "true" }

      default_tools_approval_mode is OpenAI's per-server setting (learn.chatgpt.com/docs/extend/mcp):
      it takes auto, prompt, writes or approve. The page doesn't define "prompt" or say which is the default;
      "prompt" is our pick, so Codex should ask before each Blender tool call. Check it does.

- [ ] Check it registered: codex mcp list shows "blender" as enabled.
- [ ] In Blender: press N, open the "MCP for Blender" tab, click "Connect to MCP server".
      Don't start the server in a terminal: the app starts it.
- [ ] Ask what's in your open scene. A list of your objects means it worked.

## Safety, from the add-on's docs
- [ ] Its code tool runs any Python in your Blender: save your work first, every time.
- [ ] Safe mode (BLENDER_MCP_SAFE_MODE=1) checks every script and blocks file access,
      other programs and the network; modelling, materials, rendering, saving and import/export still work.
- [ ] The connection has no password or encryption: keep it on localhost, never open the port to other machines.
- [ ] Telemetry: content is off unless you opt in; DISABLE_TELEMETRY=true also stops the anonymous usage record.
- [ ] 3D-generator keys (Meshy, Tripo and others) go in the add-on's preferences, never in a chat.

## Where it slips (blenderai.org Season 3, Dec 12, 2026: first try, no edits)
- Chess set: all 16 white pieces in their starting squares, but the board came out grey with no checks.
- Several models came out grey: the chest's oak, the plant pot.
- So check colours and materials in a render, not only the shapes.
```
