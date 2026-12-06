# Full code: GLM Claude Code Setup: Use Z.ai's GLM 5.4 Coding Plan in Claude Code

This video's files, written from Z.ai's and Anthropic's docs (checked 2026-12-05), not run. The GLM Coding Plan may only be used in officially supported tools such as Claude Code. Never commit a key.

### 1. make-the-test-folder.txt
```
# Windows: open PowerShell and type these two lines.
# If Notepad asks whether to create the file, click Yes.
# On a Mac, paste the settings block rather than typing it: TextEdit can turn typed quote marks curly,
# which breaks the file. To stop that, turn off Smart Quotes under Edit, then Substitutions.
mkdir glm-test\.claude
notepad glm-test\.claude\settings.local.json

# Mac: open Terminal and type these two lines.
mkdir -p glm-test/.claude
touch glm-test/.claude/settings.local.json && open -e glm-test/.claude/settings.local.json

# After saving settings.local.json (section 2), quit Claude Code, open a NEW PowerShell or Terminal window
# (Z.ai: "A new window is required for the changes to take effect."), then:
cd glm-test
claude
# If Claude Code asks whether you trust this folder, choose yes: the folder's settings switch on after that.
# Then type /status and look for the base URL line with https://api.z.ai/api/anthropic
# A sign-in screen instead? Anthropic's docs say a folder's settings wait for Claude Code's first setup,
# and the fix is your main settings file, the one Z.ai's page uses:
# ~/.claude/settings.json (Mac) or %USERPROFILE%\.claude\settings.json (Windows).
# If that file doesn't exist, paste the whole block from section 2 into it.
# If it exists, don't paste over it: add the "env": { ... } part inside its outer braces,
# with a comma after the entry before it, and keep everything else.
# It then changes every folder, not only glm-test, until you delete that "env" part, then /logout and /login.
```

### 2. settings.local.json
```
{
  "env": {
    "ANTHROPIC_AUTH_TOKEN": "YOUR_ZAI_API_KEY",
    "ANTHROPIC_BASE_URL": "https://api.z.ai/api/anthropic",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "glm-5.4[1m]",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "glm-5.4[1m]",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "glm-5.4[1m]",
    "CLAUDE_CODE_AUTO_COMPACT_WINDOW": "1000000",
    "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
    "DISABLE_TELEMETRY": "1",
    "CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT": "0",
    "CLAUDE_CODE_MAX_CONTEXT_TOKENS": "1000000",
    "API_TIMEOUT_MS": "3000000"
  }
}
```

### 3. gitignore-line.txt
```
# Add this line to a file called .gitignore in the glm-test folder, so git never saves your key.
.claude/settings.local.json
```

### 4. glm-in-claude-code-checklist.md
```
# GLM in Claude Code with Z.ai's coding plan: checklist (facts checked 2026-12-05)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Before you start
- [ ] Claude Code installed (Claude Code for Beginners Part 2: https://youtu.be/5yBX_yAKP7o).
- [ ] With this setup the model is GLM, not Claude. Anthropic "doesn't support routing Claude Code to non-Claude models through any gateway".
- [ ] A GLM Coding Plan: Lite, Pro or Max, from 18 USD a month (Lite, checked 2026-12-05). "Subscriptions are non-refundable once purchased": start small.
- [ ] The plan "is strictly limited to use within officially supported tools and products". Claude Code is one. Never use the key in your own scripts or apps.
- [ ] Key: sign in at https://z.ai/model-api, then Personal Coding Plan, then Plan Overview, and make a new key.
- [ ] Nothing private in the test folder: dummy code, no passwords or keys.

## Set it up (one folder only)
- [ ] Make glm-test\.claude (Windows) or glm-test/.claude (Mac) and open settings.local.json.
- [ ] Paste the settings block. Replace YOUR_ZAI_API_KEY with your key, keep the quote marks, save. On a Mac, turn off Smart Quotes (Edit, then Substitutions) so TextEdit doesn't make them curly.
- [ ] Z.ai's pages map the models more than one way: the Claude Code page's default list has GLM-5.3-Flash for all three; its manual block has glm-5.4[1m] for Opus and Sonnet and glm-5.3-flash[1m] for Haiku; its GLM-5.4 page (How to Switch Models) has glm-5.4[1m] for all three. This file follows the GLM-5.4 page. GLM-5.3-Flash spends fewer credits per token (Z.ai's credit table), so to make Lite go further you can put glm-5.3-flash[1m] back on Haiku. Check the pages on your day.
- [ ] If Claude Code says the [1m] model doesn't exist, Z.ai says to upgrade Claude Code to the latest version. This file turns automatic updates off, so update by hand.
- [ ] The block has no Fable line, so don't pick Fable in /model: Anthropic's docs say the fable alias then asks for a Claude model, and a gateway that doesn't serve it rejects the request. Stay on the default model, which uses the Opus line.
- [ ] If Claude Code asks "Do you want to use this API key", Z.ai's page says to choose Yes.
- [ ] CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC also stops Claude Code's automatic updates while it's set.
- [ ] Add .claude/settings.local.json to the folder's .gitignore. Never put a key in a committed .claude/settings.json.
- [ ] Quit Claude Code, open a new PowerShell or Terminal window, then cd glm-test and type claude. If it asks whether you trust this folder, choose yes.
- [ ] A sign-in screen instead: Anthropic's docs say a folder's settings apply only after Claude Code's first setup. The fix is your main settings file, the one Z.ai's page uses: ~/.claude/settings.json (Mac) or %USERPROFILE%\.claude\settings.json (Windows). No file yet: paste the whole block. File already there: don't paste over it; add the "env": { ... } part inside its outer braces, with a comma after the entry before it. It then changes every folder until you delete that part (see Switch back to Claude).

## Check it worked
- [ ] Type /status. The Status tab shows the base URL line (https://api.z.ai/api/anthropic). Z.ai's GLM-5.4 page adds: the Model line shows glm-5.4 or glm-5.4[1m].
- [ ] Changes not taking effect: Z.ai says to quit every Claude Code window, open a new one, and check the JSON for wrong variable names and missing or extra commas.
- [ ] Still going to the wrong place: settings-file values win over values set in the terminal. Check the settings files.

## What you give up
- [ ] Remote Control and voice dictation are unavailable while the key is set.
- [ ] The model is GLM, not Claude: for problems, follow Z.ai's guide.

## Credits, price and privacy (checked 2026-12-05; these change)
- [ ] Credits every 5 hours / every week: Lite 2,000 / 10,000; Pro 12,000 / 60,000; Max 28,000 / 140,000.
- [ ] Off-peak usage costs 50% of the credit rate. Peak: Monday to Friday, 14:00-18:00 Singapore time (06:00-10:00 UTC).
- [ ] Pay-as-you-go GLM-5.4: $1.40 in and $4.40 out per million tokens. Z.ai's Claude Code guide is written for the plan.
- [ ] GLM-4.7-Flash, GLM-4.5-Flash and GLM-4.6V-Flash are Free on Z.ai's price list; no Z.ai page documents them for Claude Code.
- [ ] Z.ai: personal data "generally processed in Singapore" (privacy policy, last updated 2025-09-29); API content not stored (data agreement for API services).
- [ ] Training: the privacy policy mentions training its models ("such as when we train and improve our models"); the API data agreement doesn't mention training; neither says whether what you send is used for training.

## Switch back to Claude
- [ ] This folder: delete .claude/settings.local.json and restart Claude Code.
- [ ] If you used ~/.claude/settings.json (Windows %USERPROFILE%\.claude\settings.json): delete the env block you added, then /logout and /login.

Sources: docs.z.ai/devpack/tool/claude ; docs.z.ai/devpack/overview ; docs.z.ai/devpack/faq ; docs.z.ai/guides/overview/pricing ; docs.z.ai/legal-agreement/privacy-policy ; code.claude.com/docs/en/llm-gateway ; code.claude.com/docs/en/llm-gateway-connect
```
