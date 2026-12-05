# Claude build prompt: Claude Code Free? Run It on Kimi K3, GLM or DeepSeek (and What You Give Up)

Part 1 of the Claude Code Free series. Copy everything below the line into Claude Code.

---

Use this if Claude Code already runs for you; otherwise make the file by hand as in the video. Paste this into Claude Code, started in an empty test folder (for example kimi-test). It writes this video's settings file with a placeholder key, adds the .gitignore line, and changes nothing until you say yes. You paste the real key yourself, in Notepad or TextEdit, never into the chat. Written from Anthropic's and Kimi's docs, checked 2026-12-05. Nothing here was run for the video.

Goal: in this folder only, set Claude Code up to use Kimi K3 through Kimi's Anthropic-compatible endpoint, following Kimi's guide, with a placeholder key.
Steps, in order:
1. Tell me the full path of the current folder. If it holds a .git folder with commits, or any file that isn't mine to test with, stop and ask me before going on.
2. Show me the exact file you plan to write at .claude/settings.local.json, with this content, and wait for my yes:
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
3. If .claude/settings.local.json already exists, don't overwrite it: show me what's in it and stop.
4. After my yes, write the file, then add the line .claude/settings.local.json to a .gitignore file in this folder (create it if missing, and don't add the line twice).
5. Never ask me for the key, never print a key, and never write a real key anywhere. Tell me to open .claude/settings.local.json in Notepad or TextEdit myself, replace YOUR_KIMI_API_KEY with my key from platform.kimi.ai, keep the quote marks, and save.
6. Tell me to quit Claude Code and start it again in this folder, answer yes if it asks whether I trust this folder, then type /status and check that the base URL line shows https://api.moonshot.ai/anthropic. If it opens on a sign-in screen instead, tell me that Anthropic's docs say a folder's settings apply only after first-run setup, and that the fix is the same env block in my main settings file, as Kimi's guide does; tell me to add it there myself, never to paste over a file that already exists, and that it then changes every folder until I delete it. Don't edit that file for me.
7. Tell me how to undo it: delete .claude/settings.local.json and restart Claude Code.
Safety: change nothing outside this folder. Don't touch ~/.claude/settings.json, any other folder's settings, or git history. Don't install anything, don't run any network command, and don't commit anything.
Output: the two files you wrote, with the key still a placeholder, and the three things I do next.
