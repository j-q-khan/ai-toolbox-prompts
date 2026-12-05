# Claude build prompt: DeepSeek Claude Code Setup: Run Claude Code on DeepSeek V4 for Cents

Part 3 of the Claude Code Free series. Copy everything below the line into Claude Code.

---

Use this if Claude Code already runs for you; otherwise make the file by hand as in the description. Paste this into Claude Code, started in an empty test folder (for example deepseek-test). It writes this video's settings file with a placeholder key, adds the .gitignore line, and changes nothing until you say yes. You paste the real key yourself, in Notepad or TextEdit, never into the chat. Written from DeepSeek's and Anthropic's docs, checked 2026-12-05. Nothing here was run for the video.

Goal: in this folder only, keep Claude Code pointed at DeepSeek's Anthropic-format endpoint with the nine values from DeepSeek's "Integrate with Claude Code" guide, with a placeholder key.
Steps, in order:
1. Tell me the full path of the current folder. If it holds a .git folder with commits, or any file that isn't mine to test with, stop and ask me before going on.
2. Show me the exact file you plan to write at .claude/settings.local.json, with this content, and wait for my yes:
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
3. If .claude/settings.local.json already exists, don't overwrite it: show me what's in it and stop.
4. After my yes, write the file, then add the line .claude/settings.local.json to a .gitignore file in this folder (create it if missing, and don't add the line twice).
5. Never ask me for the key, never print a key, and never write a real key anywhere. Tell me to open .claude/settings.local.json in Notepad or TextEdit myself, replace YOUR_DEEPSEEK_API_KEY with a fresh key from platform.deepseek.com, keep the quote marks, and save.
6. Tell me to keep the ANTHROPIC_DEFAULT_OPUS_MODEL line as it is: DeepSeek maps model names starting with claude-opus to deepseek-v4-pro, billed at the V4 Pro price.
7. Tell me to quit Claude Code and start it again in this folder, answer yes if it asks whether I trust this folder, then type /status and check that the Anthropic base URL line shows https://api.deepseek.com/anthropic. If it opens on a sign-in screen instead, tell me that Anthropic's docs say a folder's settings apply only after first-run setup, and that DeepSeek's own terminal lines (in this video's files) work before it, because a terminal variable is read first. Don't edit any other settings file for me.
8. Tell me how to undo it: delete .claude/settings.local.json, restart Claude Code, and log in to Claude again if Remote Control or voice dictation is needed.
Safety: change nothing outside this folder. Don't touch ~/.claude/settings.json, any other folder's settings, or git history. Don't install anything, don't run any network command, and don't commit anything.
Output: the two files you wrote, with the key still a placeholder, and the three things I do next.
