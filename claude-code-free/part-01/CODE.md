# Full code: Claude Code Free? Run It on Kimi K3, GLM or DeepSeek (and What You Give Up)

This video's files, written from Anthropic's and Kimi's docs (checked 2026-12-05), not run. Use a fresh key, keep your spending small, and never commit a key.

### 1. make-the-test-folder.txt
```
# Windows: open PowerShell and type these two lines.
# If Notepad asks whether to create the file, click Yes.
# On a Mac, paste the settings block rather than typing it: TextEdit can turn typed quote marks curly,
# which breaks the file. To stop that, turn off Smart Quotes under Edit, then Substitutions.
mkdir kimi-test\.claude
notepad kimi-test\.claude\settings.local.json

# Mac: open Terminal and type these two lines.
mkdir -p kimi-test/.claude
touch kimi-test/.claude/settings.local.json && open -e kimi-test/.claude/settings.local.json

# After saving settings.local.json (section 2), start Claude Code in the folder:
cd kimi-test
claude
# If Claude Code asks whether you trust this folder, choose yes: the folder's settings switch on after that.
# Then type /status and look for the base URL line with https://api.moonshot.ai/anthropic
# A sign-in screen instead? Anthropic's docs say a folder's settings wait for Claude Code's first setup,
# and the fix is your main settings file, the one Kimi's guide uses:
# ~/.claude/settings.json (Mac) or %USERPROFILE%\.claude\settings.json (Windows).
# If that file doesn't exist, paste the whole block from section 2 into it.
# If it exists, don't paste over it: add the "env": { ... } part inside its outer braces,
# with a comma after the entry before it, and keep everything else.
# It then changes every folder, not only kimi-test, until you delete that "env" part, then /logout and /login.
```

### 2. settings.local.json
```
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://api.moonshot.ai/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "YOUR_KIMI_API_KEY",
    "ANTHROPIC_MODEL": "kimi-k3[1m]",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "kimi-k3[1m]",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "kimi-k3[1m]",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "kimi-k3[1m]",
    "ANTHROPIC_DEFAULT_FABLE_MODEL": "kimi-k3[1m]",
    "CLAUDE_CODE_SUBAGENT_MODEL": "kimi-k3[1m]",
    "CLAUDE_CODE_AUTO_COMPACT_WINDOW": "1000000",
    "CLAUDE_CODE_EFFORT_LEVEL": "max"
  }
}
```

### 3. gitignore-line.txt
```
# Add this line to a file called .gitignore in the kimi-test folder, so git never saves your key.
.claude/settings.local.json
```

### 4. claude-code-on-kimi-checklist.md
```
# Claude Code on Kimi K3: checklist (facts checked 2026-12-05)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Before you start
- [ ] Claude Code installed (Claude Code for Beginners Part 2: https://youtu.be/5yBX_yAKP7o).
- [ ] Claude's Free plan doesn't include Claude Code. With this setup the model is Kimi K3, not Claude.
- [ ] Anthropic "doesn't support routing Claude Code to non-Claude models through any gateway".
- [ ] A fresh key from platform.kimi.ai, made for this test. Keep your spending small.
- [ ] Nothing private in the test folder: dummy code, no passwords or keys.

## Set it up (one folder only)
- [ ] Make kimi-test\.claude (Windows) or kimi-test/.claude (Mac) and open settings.local.json.
- [ ] Paste the settings block. Replace YOUR_KIMI_API_KEY with your key, keep the quote marks, save. On a Mac, turn off Smart Quotes (Edit, then Substitutions) so TextEdit doesn't make them curly.
- [ ] Keep every line: Kimi says setting only some "makes the corresponding scenarios fail silently".
- [ ] Add .claude/settings.local.json to the folder's .gitignore. Never put a key in a committed .claude/settings.json.
- [ ] Quit Claude Code if it was running, then cd kimi-test and type claude. If it asks whether you trust this folder, choose yes.
- [ ] A sign-in screen instead: Anthropic's docs say a folder's settings apply only after Claude Code's first setup. The fix is your main settings file, the one Kimi's guide uses: ~/.claude/settings.json (Mac) or %USERPROFILE%\.claude\settings.json (Windows). No file yet: paste the whole block. File already there: don't paste over it; add the "env": { ... } part inside its outer braces, with a comma after the entry before it. It then changes every folder until you delete that part (see Switch back to Claude).

## Check it worked
- [ ] Type /status. The Status tab shows the base URL line (https://api.moonshot.ai/anthropic) and an Auth token line.
- [ ] A 401 error: the key is wrong or was made on a different platform. Copy it again from platform.kimi.ai.
- [ ] Still going to the wrong place: settings-file values win over values set in the terminal. Check the settings files.

## What you give up
- [ ] Remote Control and voice dictation are unavailable while the key is set.
- [ ] Your Claude plan's usage limits don't apply to these requests: Kimi bills them.

## Price and privacy (checked 2026-12-05; prices change)
- [ ] Kimi prices: https://platform.kimi.ai/docs/pricing/chat
- [ ] DeepSeek Flash: $0.30 in (cache miss) and $1.20 out per million tokens at peak, half off-peak.
- [ ] Z.ai GLM-5.4: $1.40 in and $4.40 out per million tokens; GLM Coding Plan from 18 USD a month.
- [ ] None of the three documents a free way to run Claude Code.
- [ ] Kimi: API data "will not be used to train or improve Kimi models"; storage country not named.
- [ ] Z.ai: data "generally processed in Singapore"; API content not stored; training not stated.
- [ ] DeepSeek: personal data stored in the People's Republic of China (privacy policy for its apps and website, Feb 10, 2026); API training not stated.

## Switch back to Claude
- [ ] This folder: delete .claude/settings.local.json and restart Claude Code.
- [ ] If you used ~/.claude/settings.json (Windows %USERPROFILE%\.claude\settings.json): delete the env block you added, then /logout and /login.

Sources: code.claude.com/docs/en/llm-gateway ; code.claude.com/docs/en/llm-gateway-connect ; platform.kimi.ai/docs/guide/claude-code-kimi ; kimi.com/en/help/kimi-api/api-data-security ; api-docs.deepseek.com/quick_start/pricing ; docs.z.ai/guides/overview/pricing ; docs.z.ai/legal-agreement/privacy-policy ; cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html
```
