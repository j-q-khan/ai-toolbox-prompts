# Claude build prompt: GLM Claude Code Setup: Use Z.ai's GLM 5.4 Coding Plan in Claude Code

Part 4 of the Claude Code Free series. Copy everything below the line into Claude Code.

---

Use this if Claude Code already runs for you; otherwise make the file by hand as in the video. Paste this into Claude Code, started in an empty test folder (for example glm-test). It writes this video's settings file with a placeholder key, adds the .gitignore line, and changes nothing until you say yes. You paste the real key yourself, in Notepad or TextEdit, never into the chat. Written from Z.ai's and Anthropic's docs, checked 2026-12-05. Nothing here was run for the video. The GLM Coding Plan may only be used in officially supported tools; Claude Code is one.

Goal: in this folder only, set Claude Code up to use GLM through Z.ai's GLM Coding Plan, following the manual configuration on Z.ai's Claude Code page with the model lines from Z.ai's GLM-5.4 page (How to Switch Models), with a placeholder key.
Steps, in order:
1. Tell me the full path of the current folder. If it holds a .git folder with commits, or any file that isn't mine to test with, stop and ask me before going on.
2. Show me the exact file you plan to write at .claude/settings.local.json, with this content, and wait for my yes:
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
3. If .claude/settings.local.json already exists, don't overwrite it: show me what's in it and stop.
4. After my yes, write the file, then add the line .claude/settings.local.json to a .gitignore file in this folder (create it if missing, and don't add the line twice).
5. Never ask me for the key, never print a key, and never write a real key anywhere. Tell me to open .claude/settings.local.json in Notepad or TextEdit myself, replace YOUR_ZAI_API_KEY with my key from Z.ai's Personal Coding Plan, Plan Overview page, keep the quote marks, and save.
6. Tell me that Z.ai's pages map the models more than one way (the Claude Code page's default list has GLM-5.3-Flash for all three; its manual block puts glm-5.3-flash[1m] on Haiku, which spends fewer credits; its GLM-5.4 page puts glm-5.4[1m] on all three), that this file follows the GLM-5.4 page, and that I should check the pages on my day in case the names changed. If Claude Code says the [1m] model doesn't exist, tell me Z.ai says to upgrade Claude Code, and that this file turns automatic updates off, so I update it by hand.
7. Tell me to quit Claude Code, open a new terminal window, start Claude Code in this folder, answer yes if it asks whether I trust this folder, then type /status and check that the base URL line shows https://api.z.ai/api/anthropic. If it opens on a sign-in screen instead, tell me that Anthropic's docs say a folder's settings apply only after first-run setup, and that the fix is the same env block in my main settings file, as Z.ai's page does; tell me to add it there myself, never to paste over a file that already exists, and that it then changes every folder until I delete it. Don't edit that file for me.
8. Tell me how to undo it: delete .claude/settings.local.json and restart Claude Code.
Safety: change nothing outside this folder. Don't touch ~/.claude/settings.json, any other folder's settings, or git history. Don't install anything (not Z.ai's helper or script either), don't run any network command, and don't commit anything.
Output: the two files you wrote, with the key still a placeholder, and the three things I do next.
