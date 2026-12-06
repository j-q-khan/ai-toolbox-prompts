# Claude build prompt: GitHub Claude Code Setup: Let Claude Open and Fix Pull Requests on Your Repo

Part 3 of the GitHub with AI series. Use this in Claude Code (it isn't on Claude's Free plan; Claude Code for Beginners shows the install), started inside your own clone of a throwaway public repo such as test-todo-app, with the GitHub CLI signed in (gh auth login). It makes one branch and one small change, shows you everything first, and opens the pull request as a draft with gh, changing nothing until you say yes. Written from Anthropic's docs and the GitHub CLI manual, checked 2026-12-05. Nothing here was run for the video.

What you need: Claude Code installed and signed in (it wasn't on Claude's Free plan when checked, 2026-12-05; Claude Code for Beginners shows the install: https://youtu.be/5yBX_yAKP7o), the GitHub CLI signed in (https://cli.github.com, then gh auth login), and your own clone of a throwaway public repo with nothing private in it.

Copy everything below the line into Claude Code.

---

Goal: in this throwaway repo only, make one small change on a new branch and open it as a draft pull request with gh, so I can review it before anything is merged.
Steps, in order:
1. Run git remote -v and gh repo view, and tell me which GitHub repo this folder belongs to. If it isn't a throwaway test repo of mine, stop and ask me before going on.
2. Run git status. If there are uncommitted changes, stop and ask me what to do with them.
3. Propose a branch name (for example add-todo-list) and a small change (for example a short to-do section at the bottom of README.md, three made-up items), show me the exact text, and wait for my yes.
4. After my yes, make the branch, make the change and show me the diff, then show me a one-line commit message and wait for my yes before you commit.
5. Show me a pull request title and a two-sentence description, using the template in pull-request-template.md if this folder has one, and wait for my yes.
6. After my yes, push the branch and run gh pr create --draft with that title and body, against the repo's default branch, and give me the pull request's link.
7. Tell me how to review it on GitHub (Files changed), and that I can mark it ready for review myself when I'm happy.
Safety: work only in this folder and this repo. Never push to the default branch, never merge, never force-push, never delete a branch, never change a workflow file or repository settings, never install anything, and never ask for, print or write a password, key or token.
Output: the branch name, the commit, and the draft pull request's link.
