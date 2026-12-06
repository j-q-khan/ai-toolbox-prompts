# Claude build prompt: How to Use GitHub with Claude: Repos, Commits and Pull Requests for Beginners (2026)

Part 1 of the GitHub with AI series. Use this only if Claude Code already runs for you (Claude Code for Beginners shows the install); everything in the video works without it, in the browser. Paste this into Claude Code, started in a new, empty test folder (for example github-test). It writes the README to-do section, a one-line commit message and a pull request text as three small files for you to check, runs no Git commands, and changes nothing until you say yes. You then paste the texts on GitHub yourself, as in the video. Written from GitHub's and Anthropic's docs, checked 2026-12-05. Nothing here was run for the video.

What you need: Claude Code installed and signed in (it isn't on Claude's Free plan; Claude Code for Beginners shows the install: https://youtu.be/5yBX_yAKP7o), and a new, empty test folder. Your repo itself stays on GitHub: you paste the texts there in the browser.

Copy everything below the line into Claude Code.

---

Goal: in this empty folder only, write the three texts for one small change to a beginner's throwaway GitHub repo called test-todo-app, so I can paste them on GitHub in the browser.
Steps, in order:
1. Tell me the full path of the current folder. If it isn't empty, stop and ask me before going on.
2. Ask me what my repo is for in one sentence, then show me a to-do list section for its README file (a Markdown heading and three bullet points at most, made-up items only) and wait for my yes.
3. Show me a one-line commit message for adding that section (under 60 characters, starting with a verb) and wait for my yes.
4. Show me a pull request title and a two-sentence description that ends with the line Fixes #1 on its own, and wait for my yes.
5. After each yes, write the agreed text to its own file in this folder: readme-todo-section.md, commit-message.txt and pull-request-text.md. Never overwrite a file that already exists.
6. Tell me the clicks on GitHub, in the browser: make a branch called add-todo-list from the branch menu, open README.md with the pencil (Edit file), paste the section at the bottom, Commit changes with the commit message on the add-todo-list branch, then Compare & pull request, paste the title and description, Create Pull Request, Merge pull request, Confirm merge.
Safety: write only those three files, only in this folder. Don't run git, don't touch any other folder, don't install anything, don't run any network command, and never ask for or write a password, key or token.
Output: the three files and their text, and the clicks to do next.
