# Full code: Cline in VS Code: Set It Up and Choose What It Does Without Asking

This video's file, written 2026-12-08 from Cline's own docs and its source code at the v4.1.28 tag, not run. The copyable file in `guide/open-source-coding-agents-github/part-02/` matches this block byte for byte, and `BUILD-PROMPT.md` carries the build prompt above. Save the block as cline-setup-checklist.md in any text editor.

### cline-setup-checklist.md
```
# Cline in VS Code: setup checklist (checked 2026-12-08)

Cline is an open-source coding agent (Apache-2.0, by Cline Bot Inc.) that runs as a VS Code extension.
Every step below is from Cline's own docs or its source code at version 4.1.28 (released 2026-11-26).
Nothing here was installed or run for the video. Menu names can change between versions: check your own copy.

## 1. Install (https://docs.cline.bot/getting-started/installing-cline)
- [ ] In VS Code, press Ctrl+Shift+X (Windows, Linux) or Cmd+Shift+X (Mac) to open Extensions.
- [ ] Type Cline.
- [ ] Click Install on the Cline extension (publisher "Cline", verified; ID saoudrizwan.claude-dev).
- [ ] Find Cline in the sidebar. By default it opens in the left sidebar, replacing your file explorer.
- [ ] Optional, recommended by the docs (https://docs.cline.bot/usage/ide): open the right sidebar with
      Option/Alt + Cmd/Ctrl + B and drag the Cline icon there, so your files stay visible on the left.
- Also works in VS Code forks such as Cursor, Windsurf, VSCodium and Antigravity (Windsurf and VSCodium use Open VSX).

## 2. Provider and model (https://docs.cline.bot/getting-started/authorizing-with-cline)
- [ ] Click the settings icon (gear) in the Cline panel.
- [ ] Choose a provider from the "API Provider" dropdown:
  - Cline (usage-billing), recommended by the docs: click Sign In (Google, GitHub or email), no API key; pay as you go with Cline credits.
  - ClinePass: Cline's monthly subscription, $9.99 a month when checked on 2026-12-08 (https://docs.cline.bot/getting-started/clinepass).
    Note: Cline's pricing page (https://cline.bot/pricing) still says "no subscriptions"; the docs describe ClinePass.
  - Your own key (BYOK): paste it into the "API Key" field. The docs list OpenRouter, Anthropic, Claude Code, OpenAI,
    Google Gemini, AWS Bedrock and DeepSeek, among others.
  - Local (Ollama, LM Studio): no key needed; the runtime must be running.
- [ ] Choose a model from the "Model" dropdown.
- Models tagged FREE are limited-time promotions with a usage quota (https://docs.cline.bot/getting-started/free-models).
  Cline's docs: "Free model usage may be used to help improve model performance and quality."

## 3. Auto-approve: what Cline does without asking (version 4.1.28 source code)
Source: https://github.com/cline/cline/blob/v4.1.28/apps/vscode/src/shared/AutoApprovalSettings.ts
and .../webview-ui/src/components/chat/auto-approve-menu/constants.ts
- [ ] Click the "Auto-approve:" bar in Cline's chat. The menu says: "Let Cline take these actions without asking for approval."
- The five switches and their defaults in version 4.1.28:
  | Switch | Default |
  |---|---|
  | Read files | on |
  | Edit files | on |
  | Execute commands | off |
  | Fetch web content | on |
  | Use MCP servers | on |
- [ ] To approve every edit yourself: turn "Edit files" off.
- [ ] Leave "Execute commands" off so commands still ask.
- [ ] Decide on "Fetch web content" and "Use MCP servers" (MCP servers are outside tools Cline can call).
- Cline's docs page (https://docs.cline.bot/features/auto-approve) still shows an older 9-item menu and recommends
  "Enable Read project files" and "Leave edits, commands, browser, and MCP off until you have a specific reason".

## 4. Plan and Act (https://docs.cline.bot/core-workflows/plan-and-act)
- The switch with "Plan" and "Act" is at the bottom of the chat box. The default is Act (code: mode default "act").
- Plan: "Cline can read your codebase, run searches, and discuss strategy, but cannot modify any files or execute commands."
- Act: Cline "retains the full context from your planning session" and can change files and run commands.
- Ctrl/Cmd + Shift + A switches between them (code: togglePlanActKeys "Meta+Shift+a").
- Optional setting: use different models for Plan and Act.

## 5. Checkpoints (https://docs.cline.bot/core-workflows/checkpoints)
- "Checkpoints are enabled by default." Cline saves a snapshot each time it modifies a file or runs a command,
  in a shadow Git repository separate from your own Git history.
- [ ] Click Compare to see what changed at a step.
- [ ] Click Restore, then pick: Restore Files, Restore Task Only, or Restore Files & Task.

## 6. Rules (https://docs.cline.bot/customization/cline-rules)
- "Rules are markdown files that provide persistent instructions across all conversations."
- Workspace rules: a .clinerules/ folder (or .cline/rules/) at the top of your folder, e.g. .clinerules/coding.md.
- Cline also detects .cursorrules, .windsurfrules and AGENTS.md. Global rules: Documents\Cline\Rules (Windows),
  ~/Documents/Cline/Rules (macOS, Linux).
- Detected rules appear in the Rules panel, where you can turn each on or off.

## 7. Also from Cline, not covered in the video
- MCP servers: the MCP Servers icon in the top toolbar, Configure tab (https://docs.cline.bot/mcp/mcp-overview).
- Cline Kanban: a "research preview" that runs CLI agents on a board in your browser, each card in its own git worktree;
  it is separate from the VS Code extension (https://docs.cline.bot/usage/kanban). The docs and the cline.bot site
  give different launch commands, so follow the page you install from.
```
