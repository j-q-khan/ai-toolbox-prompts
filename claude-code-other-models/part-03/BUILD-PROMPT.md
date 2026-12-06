# Claude build prompt: Claude Code with DeepSeek: Cheaper Runs, and the Catch

Part 3 of the Claude Code with Other Models series. Copy everything below the line into Claude Code.

What it builds: DeepSeek's nine values in one test folder's .claude/settings.local.json, with a placeholder key, plus the .gitignore line, written only after you say yes.
What you need: Claude Code installed and working (Claude Code for Beginners: https://youtu.be/5yBX_yAKP7o), a fresh DeepSeek key from platform.deepseek.com and a small top-up.
Safety: it changes two files in one test folder and nothing else; it never asks for or prints a key; it installs and runs nothing. After it, the model behind Claude Code in that folder is not Claude: Anthropic doesn't support routing Claude Code to non-Claude models through any gateway.
Use this if Claude Code already runs for you; otherwise make the file by hand as in the description. Paste this into Claude Code, started in an empty test folder (for example deepseek-test). It shows the settings file it plans to write, with a placeholder key, adds the .gitignore line, and changes nothing until you say yes. You paste the real key yourself, in Notepad or TextEdit, never into the chat. Written from DeepSeek's and Anthropic's docs, checked 2026-12-06. Nothing here was run for the video.

---

Goal: in this folder only, point Claude Code at DeepSeek with the nine values from DeepSeek's "Integrate with Claude Code" guide, with a placeholder key.
Steps, in order:
1. Tell me the full path of the current folder. If it sits inside a git repository (a .git folder here or in any folder above it), or holds any file that isn't dummy test code, stop and ask me before going on: inside a repository, Claude Code can use the settings.local.json at the repository's top folder instead of this one.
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
3. If .claude/settings.local.json already exists, don't overwrite it: show me what's in it (hide any key) and stop.
4. After my yes, first add the line .claude/settings.local.json to a .gitignore file in this folder (create it if missing, and don't add the line twice), then write the file and check it is valid JSON.
5. Never ask me for the key, never print a key, and never write a real key anywhere. Tell me to open .claude/settings.local.json in Notepad or TextEdit myself, replace YOUR_DEEPSEEK_API_KEY with a fresh key from platform.deepseek.com, keep the quote marks, and save.
6. Tell me to keep the ANTHROPIC_DEFAULT_OPUS_MODEL line as it is: DeepSeek maps model names starting with claude-opus to deepseek-v4-pro, billed at the V4 Pro price.
7. Tell me Anthropic's own words: it "doesn't support routing Claude Code to non-Claude models through any gateway". And DeepSeek's privacy policy: "we directly collect, process and store your Personal Data in People's Republic of China." So keep only dummy code in this folder.
8. Tell me to quit Claude Code and start it again in this folder, answer yes if it asks whether I trust this folder, then type /status and check that the Anthropic base URL line shows https://api.deepseek.com/anthropic. If it opens on a sign-in screen instead, tell me a folder's settings apply only after Claude Code's first-run setup. Don't edit any other settings file for me.
9. Tell me how to undo it: delete .claude/settings.local.json, restart Claude Code, and type /status to see my Claude login again.
Safety: change nothing outside this folder. Never write the key into a .claude/settings.json, because that file is committed. Don't touch ~/.claude/settings.json or git history. Don't install anything, don't run any network command, and don't commit anything.
Output: the two files you wrote, with the key still a placeholder, and the three things I do next.
