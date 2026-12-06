# Claude Code with DeepSeek: the files (Part 3)

This video's files, written from DeepSeek's and Anthropic's docs (checked 2026-12-06), not run. Use a fresh key, top up only a small amount, keep only dummy code in the folder, and never commit a key.

### 1. settings.local.json
```json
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

### 2. gitignore-line.txt
```text
# Add this line to a file called .gitignore in the deepseek-test folder before you save your key, so git never saves it.
.claude/settings.local.json
```

### 3. claude-code-on-deepseek-checklist.md
```markdown
# Claude Code on DeepSeek: checklist (facts checked 2026-12-06)

To keep a copy of any file here: paste it into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Before you start
- [ ] Claude Code installed (Claude Code for Beginners: https://youtu.be/5yBX_yAKP7o).
- [ ] With this setup the model is DeepSeek's, not Claude. Anthropic "doesn't support routing Claude Code to non-Claude models through any gateway".
- [ ] DeepSeek's privacy policy (Last Update: Feb 10, 2026): "we directly collect, process and store your Personal Data in People's Republic of China." Use a test folder with dummy code: no passwords, no keys, nothing private.
- [ ] A fresh key from platform.deepseek.com, made for this test.
- [ ] Make the deepseek-test folder outside any git repository: inside one, Claude Code can use the settings.local.json at the repository's top folder instead.
- [ ] A small top-up only. Charges come out of your topped-up balance (a granted balance is used first); error 402 means "You have run out of balance".

## Set it up (one folder)
- [ ] First add .claude/settings.local.json to the folder's .gitignore. A file you make by hand isn't kept out of git for you. Never put a key in a committed .claude/settings.json.
- [ ] In deepseek-test, make a folder called .claude and save settings.local.json in it, with your key in place of YOUR_DEEPSEEK_API_KEY and the quote marks kept. On a Mac, turn off Smart Quotes (Edit, then Substitutions) so TextEdit doesn't make them curly.
- [ ] Start claude in that folder from PowerShell (Windows) or Terminal (Mac). If it asks whether you trust this folder, choose yes.
- [ ] Type /status. The Anthropic base URL line shows https://api.deepseek.com/anthropic.
- [ ] A sign-in screen instead of a session: a folder's settings apply only after Claude Code's first-run setup. Finish that first, or use DeepSeek's terminal lines from its own guide.
- [ ] A start-up warning naming two credential sources: you're also logged in to Claude. Anthropic's fix: type /logout to use the DeepSeek key, and log in again later to go back.

## Watch the bill (prices checked 2026-12-06; they change)
- [ ] Keep ANTHROPIC_DEFAULT_OPUS_MODEL on deepseek-flash: DeepSeek maps names starting claude-opus to deepseek-v4-pro, "billed at the V4 Pro price".
- [ ] Flash per million tokens: $0.30 in (cache miss) and $1.20 out at peak; $0.15 and $0.60 off-peak.
- [ ] V4 Pro per million tokens: $1.32 in (cache miss) and $3.96 out at peak; $0.66 and $1.98 off-peak.
- [ ] Peak: 01:00-04:00 and 06:00-10:00 UTC, Monday to Friday, excluding Chinese public holidays. All other hours are off-peak, weekends included.
- [ ] On some Claude Code requests, DeepSeek says the output limit "does not provide a strict output-token limit", so a small balance is your real limit.
- [ ] Web search: "The search requests themselves are not billed"; summing up the results costs tokens.

## What you give up
- [ ] DeepSeek ignores some request fields Claude Code can send, among them budget_tokens (the thinking budget) and cache_control (caching hints). Features that rely on them may behave differently.
- [ ] Remote Control is off while ANTHROPIC_BASE_URL points at a non-Anthropic host.

## Switch back to Claude
- [ ] Delete .claude/settings.local.json and restart Claude Code in that folder.
- [ ] Type /status: your Claude login shows again. If you used /logout, log in to Claude again.

Sources: api-docs.deepseek.com/quick_start/agent_integrations/claude_code ; api-docs.deepseek.com/quick_start/pricing ; api-docs.deepseek.com/guides/anthropic_api ; api-docs.deepseek.com/quick_start/error_codes ; cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html ; code.claude.com/docs/en/llm-gateway ; code.claude.com/docs/en/llm-gateway-connect ; code.claude.com/docs/en/settings
```
