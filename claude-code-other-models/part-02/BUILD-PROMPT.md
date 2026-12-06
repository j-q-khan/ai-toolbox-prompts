# Claude build prompt: Claude Code with OpenRouter: One Key, Many Models

Part 2 of the Claude Code with Other Models series. Copy everything below the line into Claude Code.

What it builds: the env block for your user settings file that points Claude Code at OpenRouter (the three values from OpenRouter's Claude Code guide), with a placeholder key, written only after you say yes.
What you need: Claude Code installed and working (Claude Code for Beginners: https://youtu.be/5yBX_yAKP7o), and an OpenRouter account with a fresh key and a small amount of credits.
Safety: it changes one file, your user settings file, and nothing else; it never asks for, prints or writes a real key; it installs and runs nothing. OpenRouter: "Claude Code with OpenRouter is only guaranteed to work with the Anthropic first-party provider." Anthropic "doesn't support routing Claude Code to non-Claude models through any gateway".
Use this if Claude Code already runs for you; otherwise make the file by hand as in the description. Paste this into Claude Code, started in an empty test folder (for example openrouter-test). It shows the settings block it plans to write, with a placeholder key, and changes nothing until you say yes. You paste the real key yourself, in Notepad or TextEdit, never into the chat. Written from OpenRouter's and Anthropic's docs, checked 2026-12-06. Nothing here was run for the video.

---

Goal: point Claude Code at OpenRouter with the three values from OpenRouter's Claude Code guide, in my user settings file, with a placeholder key.
Steps, in order:
1. Tell me the full path of my user settings file: %USERPROFILE%\.claude\settings.json on Windows, ~/.claude/settings.json on a Mac. If it exists, show me what's in it now, and never print any value that looks like a key.
2. Show me the exact file you plan to write, with these three values added inside its env block (keep every other setting as it is), and wait for my yes:
   "ANTHROPIC_BASE_URL": "https://openrouter.ai/api"
   "ANTHROPIC_AUTH_TOKEN": "YOUR_OPENROUTER_KEY"
   "ANTHROPIC_API_KEY": ""
3. If the env block already sets ANTHROPIC_BASE_URL, ANTHROPIC_AUTH_TOKEN or ANTHROPIC_API_KEY, don't overwrite them: show me those lines (hide any key) and stop.
4. After my yes, write the file, then check it is still valid JSON.
5. Never ask me for the key, never print a key, and never write a real key anywhere. Tell me to open the file in Notepad or TextEdit myself, replace YOUR_OPENROUTER_KEY with a fresh key from openrouter.ai, keep the quote marks, and save.
6. Tell me OpenRouter's own words: "Claude Code with OpenRouter is only guaranteed to work with the Anthropic first-party provider." And Anthropic's: it "doesn't support routing Claude Code to non-Claude models through any gateway".
7. Tell me to quit Claude Code and start it again, then type /status and check that the Auth token line names ANTHROPIC_AUTH_TOKEN. If it names ANTHROPIC_API_KEY or a Claude account instead, the settings didn't reach Claude Code.
8. Tell me how to undo it: delete those three lines from the env block, restart Claude Code, and type /status to see my Claude login again.
Safety: change nothing but that one file. Never write the key into any .claude/settings.json inside a code folder, because that file is committed. Don't install anything, don't run any network command, and don't commit anything.
Output: the file you wrote, with the key still a placeholder, and the three things I do next.
