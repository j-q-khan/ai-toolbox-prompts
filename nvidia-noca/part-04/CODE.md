# Full code: NVIDIA NOCA Safety: The Five Controls That Keep a Computer Use Agent in Scope

The approval and evidence commands from NVIDIA's Quickstart page, in the page's order, typed exactly as the page gives them, not run by us; the numbered # lines are ours. docs-native and docs-screenshot-1 are the docs' example sandbox and task names; use your own. These apply to a Native task (Lite and Codex have no approval prompts). Read every line before you use it, and run it only on a spare machine or a VM.

### Exact-call approvals: see what the agent is asking, then answer (Quickstart)
```
# 1. List the pending request
noca task feedback list docs-native --task-id docs-screenshot-1
# 2. Enter the request ID, then send the approval
read -r -p 'Approval request ID: ' REQUEST_ID
noca task respond docs-native --task-id docs-screenshot-1 \
  --request-id "$REQUEST_ID" --decision approve
# 3. Resume the same task (no --query when resuming)
noca task start docs-native --task-id docs-screenshot-1
```

### Evidence-gated completion: check the result against its evidence (Quickstart)
```
# 4. Confirm the task finished, read the answer, inspect the evidence
noca task status docs-native --task-id docs-screenshot-1
noca task result docs-native --task-id docs-screenshot-1
noca task events docs-native --task-id docs-screenshot-1 --limit 100
```
