# Full code: Agent Harness Explained: The Loop, Tools and Rules Around an AI Model

Two files from this video: a map of each part of an agent harness and where you set it in Claude Code and Codex (from the makers' docs, checked 2026-12-15), and a short Python sketch of the agent loop with a pretend model (written for this video and not run; traced by hand, it prints "Done: I listed the files in this folder."). The sketch needs Python 3 and nothing else.

### loop_sketch.py
```
# loop_sketch.py: the agent loop in about twenty-five lines, with a pretend model.
# From AI Harness Engineering, Part 1 (Agent Harness Explained).
# Written from Anthropic's and OpenAI's docs, checked 2026-12-15. Not run for the video.
# No API key, no network, nothing to install: Python 3 only.
# The model below is a stand-in that returns two scripted replies, so you can trace the loop by hand.
# For a loop that calls a real model, see "LLM Agent From Scratch" (Multi-Agent AI, Part 3): https://youtu.be/iQFP_tttsg0
import pathlib

ALLOWED_TOOLS = {"list_files"}  # the permission check: only these tools may run


def list_files(folder="."):  # the one tool: it only lists file names, it never opens or changes a file
    return sorted(p.name for p in pathlib.Path(folder).iterdir())


TOOLS = {"list_files": list_files}


def fake_model(messages):  # stands in for the AI model: first it asks for a tool, then it answers
    if not any(m["role"] == "tool" for m in messages):
        return {"tool": "list_files", "args": {}}
    return {"text": "Done: I listed the files in this folder."}


def run(task, max_turns=5):
    messages = [{"role": "system", "content": "You are a careful coding agent."},
                {"role": "user", "content": task}]
    for _ in range(max_turns):  # the loop, with a turn limit the model can't change
        reply = fake_model(messages)
        if "tool" not in reply:  # no tool call: the model is finished
            return reply["text"]
        name = reply["tool"]
        if name in ALLOWED_TOOLS:  # the harness, not the model, decides what runs
            result = TOOLS[name](**reply["args"])
        else:
            result = "Blocked: " + name + " is not on the allowed list."
        messages.append({"role": "tool", "content": str(result)})
    return "Stopped: hit the turn limit."


if __name__ == "__main__":
    print(run("What files are in this folder?"))
```

### harness-map.md
```
# Harness map: each part of an agent harness, and where you set it in Claude Code and Codex

From AI Harness Engineering, Part 1 (Agent Harness Explained). Every row is from the makers' own docs, checked 2026-12-15 (code.claude.com and learn.chatgpt.com, where OpenAI's Codex docs now sit). Nothing here was run for the video. Commands and paths change often: check the linked page before you rely on a row.

## What a harness is, in the sources' own words

- Anthropic, Claude Code glossary, "Agentic harness": "The tools, context management, and execution environment that turn a language model into a capable coding agent. Claude Code is the harness; Claude is the model inside it. The harness supplies file access, shell execution, permission gating, memory loading, and the loop that chains actions together." (https://code.claude.com/docs/en/glossary)
- Anthropic, "Effective harnesses for long-running agents" (Justin Young, 26 November 2025), the earliest agent-sense use we found: "The Claude Agent SDK is a powerful, general-purpose agent harness adept at coding" (https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- OpenAI, "Unlocking the Codex harness: how we built the App Server" (Celia Chen, 4 February 2026): the Codex harness is "the agent loop and logic that underlies all Codex experiences." (https://openai.com/index/unlocking-the-codex-harness/)
- Birgitta Böckeler (Thoughtworks), "Harness engineering for coding agent users", martinfowler.com, 2 April 2026: "The term harness has emerged as a shorthand to mean everything in an AI agent except the model itself". Her Figure 1 shows the model at the core, the coding agent's builder harness around it, and the coding agent's user harness as the outermost ring. (https://martinfowler.com/articles/harness-engineering.html)

Two meanings, then: the product itself (Claude Code, Codex: the builder's harness), and what you add around it (your instructions, settings, hooks and checks: the user harness).

## The parts, side by side

| Part | What it does | Claude Code: where you set it | Codex: where you set it |
|---|---|---|---|
| The agent loop | The model asks for a tool, the harness runs it and returns the result, and the model goes again until it's done. Anthropic: "gather context, take action, and verify results." | Built in. "You can interrupt at any point to steer Claude in a different direction." The Claude Agent SDK gives you "the same tools, agent loop, and context management that power Claude Code" from Python or TypeScript. | Built in ("the agent loop and logic that underlies all Codex experiences"). |
| Tools | What the agent can do besides write text: open and edit files, run commands, search. | Built-in tools; see the tools reference. | Built-in tools. |
| MCP servers (extra tools) | MCP is "an open standard for connecting AI tools to external data sources and services". | `claude mcp add`, or a `.mcp.json` file in the repo; list them with `/mcp`. | `codex mcp add`, or an `[mcp_servers.NAME]` table in `config.toml`. |
| Permissions | What it may do without asking you. | Permission modes (`default`, shown as Manual, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`), cycled with Shift+Tab; allow, ask and deny rules with `/permissions` or in `.claude/settings.json`. | A sandbox plus an approval policy: `sandbox_mode` and `approval_policy` in `config.toml`, or `/permissions` in a session. |
| Instructions | A Markdown file of standing rules, loaded every session. | `CLAUDE.md` (or `.claude/CLAUDE.md`); edit with `/memory`. Claude Code v2.1.277 or later loads `AGENTS.md` when there's no `CLAUDE.md` (set Project instructions in `/config` to load both). Anthropic: CLAUDE.md files "aren't enforced configuration". | `AGENTS.md`, from the repo root down to your folder (`~/.codex/AGENTS.md` for your own defaults); 32 KiB in total by default. |
| Hooks | Scripts that run at a fixed point, every time. Anthropic: hooks "fire at fixed lifecycle points rather than at the model's discretion." | `hooks` in `.claude/settings.json` (or `~/.claude/settings.json`); view them with `/hooks`. | `.codex/hooks.json` in a trusted repo, or `[hooks]` in `config.toml`. |
| Subagents | Helper agents, each with its own context window, instructions and tool access. | `.claude/agents/` (this repo) or `~/.claude/agents/` (all your repos). | `.codex/agents/` (this repo) or `~/.codex/agents/`. |
| Context management | What the model can see at once, and how it's trimmed when it fills up. | `/context` shows what's using space; `/compact` summarizes the conversation. | `/status` shows remaining context; `/compact` summarizes the chat. |
| Checks on its work | A check the agent can run that comes back pass or fail. Anthropic's glossary: without one, "the only thing deciding the agent is finished is the agent itself." | A test command named in `CLAUDE.md`, a Stop hook, or `/goal` (Parts 3 and 4 of this series). | A test command in `AGENTS.md`, or a `Stop` hook. |

## Pages used (checked 2026-12-15)

- Claude Code glossary: https://code.claude.com/docs/en/glossary
- How Claude Code works: https://code.claude.com/docs/en/how-claude-code-works
- Explore the context window: https://code.claude.com/docs/en/context-window
- Commands: https://code.claude.com/docs/en/commands
- Memory (CLAUDE.md and AGENTS.md): https://code.claude.com/docs/en/memory
- Permission modes: https://code.claude.com/docs/en/permission-modes
- Hooks: https://code.claude.com/docs/en/hooks
- Subagents: https://code.claude.com/docs/en/sub-agents
- MCP: https://code.claude.com/docs/en/mcp
- Codex, AGENTS.md: https://learn.chatgpt.com/docs/agent-configuration/agents-md
- Codex, config basics: https://learn.chatgpt.com/docs/config-file/config-basic
- Codex, approvals and security: https://learn.chatgpt.com/docs/agent-approvals-security
- Codex, hooks: https://learn.chatgpt.com/docs/hooks
- Codex, subagents: https://learn.chatgpt.com/docs/agent-configuration/subagents
- Codex, MCP: https://learn.chatgpt.com/docs/extend/mcp
- Codex, slash commands: https://learn.chatgpt.com/docs/cli/slash-commands
```
