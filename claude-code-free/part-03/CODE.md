# Full code: DeepSeek Claude Code Setup: Run Claude Code on DeepSeek V4 for Cents

This video's files, written from DeepSeek's and Anthropic's docs (checked 2026-12-05), not run. Use a fresh key, top up only a small amount, and never commit a key.

### 1. deepseek-terminal-lines.txt
```
# Claude Code on DeepSeek: the lines from DeepSeek's "Integrate with Claude Code" page (checked 2026-12-05).
# Replace YOUR_DEEPSEEK_API_KEY with a fresh key from platform.deepseek.com, made only for this test.
# These last only for this terminal window: start Claude Code from the same window.
# On a Mac, the quote marks around deepseek-flash[1m] are ours (DeepSeek's page shows none): they stop the shell reading [1m] as a filename pattern.
# PowerShell and Terminal may keep a history of what you type, so a fresh key with a small top-up limits the harm.

# Windows (PowerShell)
mkdir deepseek-test
cd deepseek-test
$env:ANTHROPIC_BASE_URL="https://api.deepseek.com/anthropic"
$env:ANTHROPIC_AUTH_TOKEN="YOUR_DEEPSEEK_API_KEY"
$env:ANTHROPIC_MODEL="deepseek-flash[1m]"
$env:ANTHROPIC_DEFAULT_OPUS_MODEL="deepseek-flash[1m]"
$env:ANTHROPIC_DEFAULT_SONNET_MODEL="deepseek-flash[1m]"
$env:ANTHROPIC_DEFAULT_HAIKU_MODEL="deepseek-flash"
$env:CLAUDE_CODE_SUBAGENT_MODEL="deepseek-flash"
$env:CLAUDE_CODE_EFFORT_LEVEL="max"
$env:CLAUDE_CODE_AUTO_COMPACT_WINDOW="786432"
claude

# Mac (Terminal)
mkdir deepseek-test
cd deepseek-test
export ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic
export ANTHROPIC_AUTH_TOKEN=YOUR_DEEPSEEK_API_KEY
export ANTHROPIC_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_OPUS_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_SONNET_MODEL="deepseek-flash[1m]"
export ANTHROPIC_DEFAULT_HAIKU_MODEL=deepseek-flash
export CLAUDE_CODE_SUBAGENT_MODEL=deepseek-flash
export CLAUDE_CODE_EFFORT_LEVEL=max
export CLAUDE_CODE_AUTO_COMPACT_WINDOW=786432
claude

# In Claude Code: if it asks whether you trust this folder, choose yes. Then type /status:
# the Anthropic base URL line should show https://api.deepseek.com/anthropic, and an Auth token line should name ANTHROPIC_AUTH_TOKEN.
# No base URL line? The variables didn't reach Claude Code: quit it and start it from the window where you pasted them.
# A 400 error saying "Extra inputs are not permitted"? Anthropic's fix is one more line before claude:
#   Windows: $env:CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS="1"
#   Mac:     export CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1
# To go back to Claude: quit this terminal window (the variables go with it), then log in to Claude again if needed.
```

### 2. settings.local.json
```
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://api.deepseek.com/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "YOUR_DEEPSEEK_API_KEY",
    "ANTHROPIC_MODEL": "deepseek-flash[1m]",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "deepseek-flash[1m]",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "deepseek-flash[1m]",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "deepseek-flash",
    "CLAUDE_CODE_SUBAGENT_MODEL": "deepseek-flash",
    "CLAUDE_CODE_EFFORT_LEVEL": "max",
    "CLAUDE_CODE_AUTO_COMPACT_WINDOW": "786432"
  }
}
```

### 3. gitignore-line.txt
```
# Add this line to a file called .gitignore in the deepseek-test folder, so git never saves your key.
.claude/settings.local.json
```

### 4. claude-code-on-deepseek-checklist.md
```
# Claude Code on DeepSeek: checklist (facts checked 2026-12-05)

To keep a copy of any file here: paste it into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Before you start
- [ ] Claude Code installed (Claude Code for Beginners Part 2: https://youtu.be/5yBX_yAKP7o).
- [ ] With this setup the model is DeepSeek's, not Claude. Anthropic "doesn't support routing Claude Code to non-Claude models through any gateway".
- [ ] A fresh key from platform.deepseek.com, made for this test. Never share it: DeepSeek's terms say "do not share or publicly disclose your API key".
- [ ] A small top-up only. Charges come out of your topped-up balance (or a granted balance, used first); error 402 means "You have run out of balance".
- [ ] A test folder with dummy code: no passwords, no keys, nothing private.

## Set it up: the terminal way (DeepSeek's guide)
- [ ] Open PowerShell (Windows) or Terminal (Mac), make the deepseek-test folder and go into it.
- [ ] Paste the nine lines for your system from deepseek-terminal-lines.txt, with your key in place of YOUR_DEEPSEEK_API_KEY.
- [ ] Type claude in the same window. If it asks whether you trust this folder, choose yes.
- [ ] Type /status. The Anthropic base URL line shows https://api.deepseek.com/anthropic and an Auth token line names ANTHROPIC_AUTH_TOKEN.
- [ ] No base URL line: the variables didn't reach Claude Code. Quit it and start it from the window where you pasted them.
- [ ] A start-up warning naming two credential sources ("auth may not work as expected"): you're also logged in to Claude. Anthropic's fix: type /logout to use the DeepSeek key, and log in again later to go back.
- [ ] PowerShell and Terminal may keep a history of what you type, key included: that's why the key is fresh, for this test only, with a small top-up.

## Keep it for one folder (optional)
- [ ] Save settings.local.json in deepseek-test\.claude (Windows) or deepseek-test/.claude (Mac), with your key in place of YOUR_DEEPSEEK_API_KEY and the quote marks kept. On a Mac, turn off Smart Quotes (Edit, then Substitutions) so TextEdit doesn't make them curly.
- [ ] Add .claude/settings.local.json to the folder's .gitignore. Never put a key in a committed .claude/settings.json.
- [ ] A sign-in screen instead of a session: Anthropic's docs say a folder's settings apply only after Claude Code's first-run setup and trust prompt. The terminal lines work before it.
- [ ] Both set? A value in a settings file beats the same one set in the terminal.

## Watch the bill (prices checked 2026-12-05; they change)
- [ ] Keep ANTHROPIC_DEFAULT_OPUS_MODEL on deepseek-flash: DeepSeek maps names starting claude-opus to deepseek-v4-pro, "billed at the V4 Pro price".
- [ ] Flash per million tokens: $0.30 in (cache miss) and $1.20 out at peak; $0.15 and $0.60 off-peak.
- [ ] V4 Pro per million tokens: $1.32 in (cache miss) and $3.96 out at peak; $0.66 and $1.98 off-peak.
- [ ] "Off-peak rates are half of the peak rates." Peak: 01:00-04:00 and 06:00-10:00 UTC, Monday to Friday, excluding Chinese public holidays.
- [ ] V4 Pro doesn't process images ("[Unsupported Image]"); Flash accepts them.
- [ ] Web search: "The search requests themselves are not billed"; summing up the results costs tokens.

## What you give up, and privacy
- [ ] Remote Control and voice dictation are unavailable while the key is set.
- [ ] DeepSeek's privacy policy (Last Update: Feb 10, 2026): personal data is stored in the People's Republic of China.
- [ ] Whether DeepSeek trains on what Claude Code sends through its developer platform: neither the terms nor the policy says plainly (checked 2026-12-05).
- [ ] The developer terms are governed by the laws of the People's Republic of China in the mainland.

## If something goes wrong
- [ ] 401: the key is wrong. Copy it again from platform.deepseek.com.
- [ ] 402: you have run out of balance. Top up a small amount, or stop here.
- [ ] 400 "Extra inputs are not permitted": add CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1 (Anthropic's fix), in the terminal or the settings file.

## Switch back to Claude
- [ ] Terminal way: quit that terminal window; the variables go with it.
- [ ] File way: delete .claude/settings.local.json and restart Claude Code.
- [ ] Log in to Claude again to get Remote Control and voice dictation back.

Sources: api-docs.deepseek.com/quick_start/agent_integrations/claude_code ; api-docs.deepseek.com/quick_start/pricing ; api-docs.deepseek.com/guides/anthropic_api ; api-docs.deepseek.com/quick_start/error_codes ; cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html ; cdn.deepseek.com/policies/en-US/deepseek-open-platform-terms-of-service.html ; code.claude.com/docs/en/llm-gateway ; code.claude.com/docs/en/llm-gateway-connect
```
