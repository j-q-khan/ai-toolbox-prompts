# Agent Orchestration, Part 10: Human in the Loop AI Agents

Files for the video "Human in the Loop AI Agents: Where an Agent Must Stop and Ask" (The AI Toolbox).

- `settings.json`: an example project settings file for an invented small shop that sells handmade mugs. It goes in `.claude/settings.json` in the shop's folder; if that file already exists, add the `"ask"` line to its `permissions` block instead of replacing the file. Its one ask rule makes Claude Code (Anthropic's coding agent) ask you before it runs the shop's publish script. JSON has no comments, so the label is here: example from "Human in the Loop AI Agents"; the shop and `publish.sh` are invented; not run.
- The hook version is below.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It helps you find the one step your agents can't undo and drafts an ask rule for it, and changes a file only after you say yes. It starts no agent and runs nothing.

## The ask rule: `.claude/settings.json` (example, not run)

```json
{
  "permissions": {
    "ask": ["Bash(./publish.sh *)"]
  }
}
```

Why this works, from Claude Code's docs (checked 2026-12-15):
- "**Ask** rules prompt for confirmation when Claude tries to use the specified tool." Rules are checked "in order: deny, then ask, then allow", so an ask rule wins over a matching allow rule.
- Claude Code "doesn't auto-approve the following in any mode, including `bypassPermissions`", and the first item on that list is "Tools matched by an explicit ask rule". The docs give an example that "still prompts you … even in auto mode".
- "A `*` at the end, with a space before it, also matches the bare command", so `Bash(./publish.sh *)` matches `./publish.sh` and `./publish.sh blue-mug`.

What it doesn't do:
- A Bash rule matches the command as Claude types it, so it "isn't a security boundary around the program". `bash publish.sh` or a different path wouldn't match. List each form your agent uses, or keep publishing behind a step that needs a person anyway.
- In a `claude -p` run (non-interactive), nobody can answer the prompt, so the call is denied instead.

## The six permission modes (checked 2026-12-15)

From "Choose a permission mode": `default` (shown as Manual; `manual` is an alias), `acceptEdits`, `plan`, `auto`, `dontAsk` and `bypassPermissions`. With Claude Code v2.1.283 or later, `auto` is the built-in starting mode for interactive terminal and VS Code sessions: "Everything, with background safety checks". `claude -p` and Agent SDK runs start in `default`. `dontAsk` denies "anything that would prompt" and is meant for "Locked-down CI and scripts"; `bypassPermissions` is for "Isolated containers and VMs only". The status bar under the prompt names the mode, and `Shift+Tab` cycles through them. https://code.claude.com/docs/en/permission-modes

## Undo for files, not for the world: `/rewind`

"Claude Code automatically tracks Claude's file edits as you work. To undo edits, run `/rewind` or its alias `/undo`." You can also press `Esc` twice when the prompt is empty. Limits: "A file that only Bash commands changed isn't tracked", most subagent edits aren't restored, and checkpoints are "Not a replacement for version control". Anything outside your computer, like a page that's already public, is out of its reach (our reasoning: checkpoints track file edits). https://code.claude.com/docs/en/checkpointing

## The hook version (example, not run)

A hook is a small program Claude Code runs at a set moment, here before a tool runs (`PreToolUse`). A hook that answers `permissionDecision: "ask"` "prompts the user to confirm". Use it when one rule can't describe the stop, for example when the script has to look at the command first. The `if` field narrows the hook to matching Bash commands, as in the docs' own example (`"if": "Bash(rm *)"`).

In `.claude/settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "if": "Bash(./publish.sh *)",
            "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/ask-before-publish.sh",
            "args": []
          }
        ]
      }
    ]
  }
}
```

`.claude/hooks/ask-before-publish.sh`, for macOS and Linux (make it executable with `chmod +x`; on Windows, the hooks docs give a PowerShell version of their example):

```bash
#!/bin/bash
# Example from "Human in the Loop AI Agents". The shop is invented. Not run.
# Answers "ask", so Claude Code shows its permission prompt with this reason.
cat > /dev/null  # the tool call arrives as JSON on stdin; this hook doesn't need it
echo '{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permissionDecisionReason": "Publishing makes the page public. Check it first."}}'
```

Other values: `allow`, `deny`, and `defer` (which "requires non-interactive mode with the `-p` flag"). Deny and ask rules "are still evaluated regardless of what the hook returns". There is also a `PermissionRequest` hook event, which fires "When a tool call needs a permission decision". https://code.claude.com/docs/en/hooks

## The same stop in code (checked 2026-12-15)

- **LangGraph** (LangChain's library for building agents as graphs, MIT): "The `interrupt` function pauses graph execution and returns a value to the caller." "LangGraph saves the current graph state and waits for you to resume execution with input." It needs a checkpointer and a thread ID; "The value passed to `Command(resume=...)` becomes the return value of the `interrupt` call." LangGraph's static breakpoints (`interrupt_before`, `interrupt_after`) are for debugging: "Static interrupts are **not** recommended for human-in-the-loop workflows." https://docs.langchain.com/oss/python/langgraph/interrupts
- **OpenAI Agents SDK** (OpenAI's kit for building agents; OpenAI makes ChatGPT, MIT): "Use the human-in-the-loop (HITL) flow to pause agent execution until a person approves or rejects sensitive tool calls." "Set `needs_approval` to `True` to always require approval or provide an async function that decides per call." Pending approvals show up in `RunResult.interruptions`; you call `state.approve(...)` or `state.reject(...)` and resume with `Runner.run(agent, state)`. https://openai.github.io/openai-agents-python/human_in_the_loop/

## Five open-source agent kits with an approval step (licences checked 2026-12-15 with the GitHub API; none archived; none installed or run)

Check each before installing: who makes it, its licence, and what its install step runs. Each is a normal package install from its maker; none pipes a remote script into a shell. None of them is made by Anthropic.

- LangGraph (LangChain, MIT): a library for building agents as graphs of steps. README: "Human-in-the-loop", linking the interrupts docs above. Install: `pip install -U langgraph`. https://github.com/langchain-ai/langgraph
- OpenAI Agents SDK for Python (OpenAI, MIT): a kit for building agents that call tools and hand work to each other. README: "Human in the loop: Built-in mechanisms for involving humans across agent runs". Install: `pip install openai-agents`. https://github.com/openai/openai-agents-python
- OpenAI Agents SDK for JavaScript and TypeScript (OpenAI, MIT): the same kit for JavaScript, with the same human-in-the-loop guide. Install: `npm install @openai/agents zod`. https://github.com/openai/openai-agents-js
- Microsoft Agent Framework (Microsoft, MIT): a kit for building agents and multi-agent workflows in Python and .NET. README: workflows that include "checkpointing, streaming, human-in-the-loop, and time-travel". Install: `pip install agent-framework`. https://github.com/microsoft/agent-framework
- Agent Development Kit, ADK (Google, Apache-2.0): a Python kit for building and testing agents. README: "Tool Confirmation: A tool confirmation flow (HITL) that can guard tool execution with explicit confirmation and custom input." Install: `pip install google-adk`. https://github.com/google/adk-python

Written from these sources, checked 2026-12-15:
- Claude Code docs, Choose a permission mode: https://code.claude.com/docs/en/permission-modes
- Claude Code docs, Configure permissions: https://code.claude.com/docs/en/permissions
- Claude Code docs, Checkpointing: https://code.claude.com/docs/en/checkpointing
- Claude Code docs, Hooks reference: https://code.claude.com/docs/en/hooks
- LangGraph docs, Interrupts: https://docs.langchain.com/oss/python/langgraph/interrupts
- OpenAI Agents SDK docs, Human-in-the-loop: https://openai.github.io/openai-agents-python/human_in_the_loop/

The mug shop, its agents, `publish.sh` and the hook's file name are our example, not defaults from any tool. Permissions and undo in Claude Code are covered in our Claude Code setup video: https://youtu.be/BLfgMUHZwb8

Nothing here was run for the video. Not affiliated with Anthropic, OpenAI, LangChain, Microsoft or Google.
