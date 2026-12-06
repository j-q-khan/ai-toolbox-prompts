# Claude build prompt: GitHub Copilot Agent Tutorial: Assign an Issue and Review Its Pull Request (2026)

Part 2 of the GitHub with AI series. Use this only if Claude Code already runs for you (Claude Code for Beginners shows the install); everything in the video works in the browser without it. Paste this into Claude Code, started in a new, empty test folder (for example copilot-test). It writes an AGENTS.md for your throwaway repo and the text of one small issue for Copilot, as two files for you to check, runs no Git commands, and changes nothing until you say yes. You then add the file and the issue on GitHub yourself, as in the video. Written from GitHub's docs, checked 2026-12-05. Nothing here was run for the video.

What you need: Claude Code installed and signed in (Claude Code for Beginners shows the install: https://youtu.be/5yBX_yAKP7o), a new, empty test folder, and a throwaway public GitHub repo with nothing private in it. Your repo itself stays on GitHub: you add the file and the issue there in the browser.

Copy everything below the line into Claude Code.

---

Goal: in this empty folder only, write an AGENTS.md and one issue text that GitHub Copilot's cloud agent can work from, for my throwaway public GitHub repo called test-todo-app.
Steps, in order:
1. Tell me the full path of the current folder. If it isn't empty, stop and ask me before going on.
2. Ask me, one question at a time: what the repo is for in one sentence, which language or files it uses, and the command that runs its tests (or "none yet").
3. Show me an AGENTS.md of 15 lines at most: what the repo is, how to run the tests, the style to keep, and the rule "change only what the issue asks; never add a password, key or token to any file". Wait for my yes.
4. Show me one small issue for Copilot: a title under 60 characters, then what to change, which files, and a "Done when" line I can check by eye. Keep it to one well-scoped task. Wait for my yes.
5. After each yes, write the agreed text to its own file in this folder: AGENTS.md and issue-for-copilot.md. Never overwrite a file that already exists.
6. Tell me the clicks on GitHub, in the browser: add AGENTS.md at the top level of the repo and commit it; then Issues, New issue, paste the title and text, Submit new issue; open the issue, Assignees, Copilot, and assign it. Then on the pull request: Files changed, comment with @copilot for fixes, Approve and run workflows if any are waiting, and merge only after I've checked it.
Safety: write only those two files, only in this folder. Don't run git or gh, don't touch any other folder, don't install anything, don't run any network command, and never ask for or write a password, key or token.
Output: the two files and their text, and the clicks to do next.
