# Agent from scratch: safety checklist (facts checked 2026-11-29)

## Before you run it
- [ ] A new, empty scratch folder, not your home folder and not real work.
- [ ] A virtual environment, switched on: you see (.venv) before your prompt.
- [ ] One exact version: pip install anthropic==2.14.0 (Python 3.10 or later).
- [ ] A throwaway API key with a low monthly spend limit (platform.claude.com/settings/spend-limits).
- [ ] The key in ANTHROPIC_API_KEY for this terminal only. Never in agent.py, a prompt or a file you might share.
- [ ] python -m py_compile agent.py passes. It checks the file without calling the model.

## In the code
- [ ] A turn cap: the loop is a for loop over MAX_TURNS (5), never a loop with no limit.
- [ ] One harmless tool on made-up data: no shell, no file writes, no network beyond the model call.
- [ ] One tool_result for every tool_use block, sent back in the next user message, straight after the model's reply.
- [ ] A failed tool sends is_error set to true. The model may try again, and the turn cap limits how often.
- [ ] Memory as notes between tasks (the last 3). The message list inside a task is never trimmed in half pairs.
- [ ] A plan-first call with no tools, printed before anything else runs.

## Check it worked
- [ ] Set MAX_TURNS = 1: the first task ends with "Stopped at the turn cap of 1." Then set it back to 5.
- [ ] The second task answers from the first task's note (it knows which flour you picked).

## Adding your own tool later
- [ ] Start with read-only tools on test data. A tool that writes, sends or spends should ask you first.
- [ ] Treat what a tool brings back from outside (web pages, email, uploads) as untrusted text.
- [ ] Keep the turn cap. If you switch to the SDK's tool runner (beta), set max_iterations.

## When you've finished
- [ ] Close the terminal, or Remove-Item Env:ANTHROPIC_API_KEY (Windows) / unset ANTHROPIC_API_KEY (Mac).
- [ ] Delete the throwaway key on platform.claude.com.

Sources: platform.claude.com/docs/en/cli-sdks-libraries/sdks/python ; platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works ; platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls ; platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner ; platform.claude.com/docs/en/api/rate-limits
