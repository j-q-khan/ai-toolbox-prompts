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
