# Full code: NVIDIA NOCA Modes Explained: Native, Codex and Lite, with MCP Servers and Approvals

The mode and MCP commands from NVIDIA's Agent sandboxes and MCP pages, in the pages' order, typed exactly as the pages give them, not run by us; the numbered # lines are ours. docs-native, lite-1, codex-1, desktop-1, cua-1, inspect-1 and research are the docs' example names, and mcp.example.com is the docs' placeholder address; use your own. Read every line before you use it, and run it only on a spare machine or a VM.

### The create flag sets the mode, and it's fixed (Quickstart, Lite mode and Agent sandboxes pages)
```
# Native: no mode flag (Quickstart; NOCA_TAG and the names are the docs' example)
noca sandbox create --name docs-native --base-tag "$NOCA_TAG" --pull-policy always
# Lite (Lite mode page)
noca sandbox create --name lite-1 --lite
# Codex: see the next block (Agent sandboxes page)
```

### Codex: build the image first, from the NOCA repository root (Agent sandboxes page, "Codex")
```
# 1. Build and verify the local Codex image
docker build -t noca-codex:local 3p_agents/codex
bash 3p_agents/codex/scripts/verify-image.sh
# 2. Create, link and check the sandbox
noca sandbox create --name codex-1 --codex
noca sandbox link codex-1 desktop-1
noca router probe codex-1
noca sandbox tools codex-1
# 3. Start a task (Codex tools run without approval prompts by default)
noca task start codex-1 --task-id inspect-1 \
  --query 'Inspect the current desktop and describe the visible applications.'
```

### MCP, Native only: register, sync, check (MCP page)
```
# 4. Register a server and list what's registered
noca mcp add research --url https://mcp.example.com/mcp \
  --summary "Search and retrieve research documents"
noca mcp list
# 5. Check from your machine, sync the sandbox (between tasks), then check from the sandbox's side
noca mcp check research
noca sandbox mcp sync cua-1
noca mcp check research --sandbox cua-1
```
