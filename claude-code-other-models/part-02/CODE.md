# Full code: Claude Code with OpenRouter: One Key, Many Models

This video's files, written from OpenRouter's and Anthropic's docs (checked 2026-12-06), not run. Use a fresh key, add only a small amount of credits, and never commit a key.

### 1. settings.json
```
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://openrouter.ai/api",
    "ANTHROPIC_AUTH_TOKEN": "YOUR_OPENROUTER_KEY",
    "ANTHROPIC_API_KEY": ""
  }
}
```

### 2. settings-with-model-lines.json
```
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://openrouter.ai/api",
    "ANTHROPIC_AUTH_TOKEN": "YOUR_OPENROUTER_KEY",
    "ANTHROPIC_API_KEY": "",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "~anthropic/claude-opus-latest[1m]",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "~anthropic/claude-sonnet-latest[1m]",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "~anthropic/claude-haiku-latest",
    "CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY": "1"
  }
}
```

### 3. gitignore-line.txt
```
# Only for the folder-only version: OpenRouter's guide also allows the same env block in .claude/settings.local.json inside one code folder.
# Add this line to that folder's .gitignore file, so git never saves your key.
.claude/settings.local.json
```

### 4. claude-code-on-openrouter-checklist.md
```
# Claude Code on OpenRouter: checklist (facts checked 2026-12-06)

To keep a copy of any file here: paste it into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Before you start
- [ ] Claude Code installed (Claude Code for Beginners: https://youtu.be/5yBX_yAKP7o).
- [ ] Anthropic "doesn't support routing Claude Code to non-Claude models through any gateway".
- [ ] OpenRouter: "Claude Code with OpenRouter is only guaranteed to work with the Anthropic first-party provider."
- [ ] A fresh key from openrouter.ai, made for this test, and a small amount of credits. "You are billed using your OpenRouter credits."
- [ ] Card credit purchases were 5.5% ($0.80 minimum) when checked, 2026-12-06. Unused credits may expire after one year.

## Set it up
- [ ] Open your user settings file: Windows %USERPROFILE%\.claude\settings.json, Mac ~/.claude/settings.json.
- [ ] Add the three values to its env block, with your key in place of YOUR_OPENROUTER_KEY and the quote marks kept. On a Mac, turn off Smart Quotes (Edit, then Substitutions) so TextEdit doesn't make them curly.
- [ ] Keep ANTHROPIC_API_KEY as "" (OpenRouter: "Must be explicitly empty").
- [ ] Never put the key in a code folder's .claude/settings.json: "That file is committed".
- [ ] Folder-only instead: the same block in .claude/settings.local.json, plus the .gitignore line.

## Check it
- [ ] Start claude in PowerShell (Windows) or Terminal (Mac) and type /status.
- [ ] The Auth token line names ANTHROPIC_AUTH_TOKEN. If it names ANTHROPIC_API_KEY or a Claude account, the settings didn't reach Claude Code: quit and start it again.
- [ ] Claude Code warns if you're also logged in to Claude: the gateway key is used for these requests, billed per token to the key's owner, not your Claude plan.

## Models
- [ ] Safer: Anthropic first with fallbacks (an OpenRouter Preset), or Anthropic only (your OpenRouter provider settings).
- [ ] Other models can be picked, but "may not work correctly with other providers".
- [ ] Optional: CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY set to 1 adds OpenRouter's models to /model, marked "From gateway".

## Free models (checked 2026-12-06; limits change)
- [ ] IDs end in :free.
- [ ] Under 10 credits ever bought: 20 requests per minute, 50 per day. 10 or more: 20 per minute, 1,000 per day.
- [ ] A negative balance can bring 402 errors, even on free models.
- [ ] One account, one key: never stretch a limit with extra accounts or keys.

## Switch back to Claude
- [ ] Delete the three lines (and any model lines) from the env block.
- [ ] Start Claude Code again and type /status: your Claude login shows again.

Sources: openrouter.ai/docs/guides/guides/claude-code-integration ; openrouter.ai/docs/faq ; openrouter.ai/docs/api/reference/limits ; code.claude.com/docs/en/llm-gateway ; code.claude.com/docs/en/llm-gateway-connect
```
