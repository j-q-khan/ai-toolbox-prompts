# Full code: NVIDIA NOCA with Claude Code: Drive a Sandboxed Desktop from Your Terminal

The commands from NVIDIA's Artifacts and skills and Agent sandboxes pages, in the pages' order, typed exactly as the pages give them, not run by us; the numbered # lines are ours. lite-1, desktop-1 and inspect-1 are the docs' example names; use your own sandbox and target names. Read every line before you use it, and run it only on a spare machine or a VM.

### Install the noca-cli skill (Artifacts and skills)
```
# 1. Bundled install from the noca command (add --dry-run to preview changes)
noca agent-skill install
```

### Create and discover a Lite sandbox (Agent sandboxes)
```
# 2. Create, link to a registered target that is not linked to another sandbox, list tools
noca sandbox create --name lite-1 --lite
noca sandbox link lite-1 desktop-1
noca sandbox tools lite-1
```

### Start and observe (Agent sandboxes)
```
# 3. Start a session and take a screenshot
noca task session start lite-1 --session-id inspect-1
noca task view lite-1
noca task session status lite-1 --session-id inspect-1 --limit 20
```

### Send a request (Agent sandboxes)
```
# 4. Read the target terminal's working directory
noca task send lite-1 --service terminal --method GET \
  --path /command/working-directory
# 5. A computer action: use a current observation and coordinates derived from it
noca task send lite-1 --service computer --method POST --path /mouse/click \
  --json '{"state_id":"<state_id>","target":{"point":{"space":"capture_px","x":120,"y":48}}}'
```

### End the session (Agent sandboxes)
```
# 6. Clean up any browser sessions or terminal work your requests created, then end the session
noca task session terminate lite-1 --status succeeded
noca task session status lite-1 --session-id inspect-1
```
