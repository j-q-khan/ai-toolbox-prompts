# Claude build prompt: Claude Code Review on GitHub: Set Up the Claude Code GitHub Action

Part 4 of the GitHub with AI series. Use this only if Claude Code already runs for you (Claude Code for Beginners shows the install); everything in the video works in the browser without it. Paste this into Claude Code, started in a local copy of your throwaway public repo (for example test-todo-app). It writes the workflow file from Anthropic's docs, word for word, shows it to you before saving, lists the repository secret for you to add by hand in GitHub's settings, runs no Git commands, and changes nothing until you say yes. Written from Anthropic's and GitHub's docs, checked 2026-12-05. Nothing here was run for the video.

What you need: Claude Code installed and signed in (Claude Code for Beginners shows the install: https://youtu.be/5yBX_yAKP7o), a local copy of a throwaway public GitHub repo with nothing private in it, and a Claude API key you'll paste only into GitHub's secret field.

Copy everything below the line into Claude Code.

---

Goal: in this folder only, add the Claude Code GitHub Action's workflow file for my throwaway public GitHub repo, and tell me what to set up by hand.
Steps, in order:
1. Tell me the full path of the current folder and whether it looks like a Git repo (a .git folder is present). If it doesn't, stop and ask me.
2. Check whether .github/workflows/claude.yml already exists. If it does, show it to me and stop; never overwrite it.
3. Show me this exact file, unchanged, as the planned .github/workflows/claude.yml, and wait for my yes:
name: Claude Code
on:
  issue_comment:
    types: [created]
  pull_request_review_comment:
    types: [created]
jobs:
  claude:
    if: contains(github.event.comment.body, '@claude')
    runs-on: ubuntu-latest
    permissions:
      contents: write
      pull-requests: write
      issues: write
      id-token: write
      actions: read
    steps:
      - uses: actions/checkout@v6
        with:
          fetch-depth: 1
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
4. After my yes, create the folders .github and .github/workflows if they're missing, and write the file with exactly that text.
5. Explain each line under permissions in one plain sentence each.
6. List what I must do by hand, in the browser, as a checklist: install the Claude GitHub App at https://github.com/apps/claude on this repo only (Only select repositories); in the repo, Settings, then Secrets and variables, then Actions, then the Secrets tab, New repository secret, Name ANTHROPIC_API_KEY, paste my key from the Claude Console into the Secret field, Add secret; commit and push the workflow file to the main branch myself (or add it in the browser, as in the video), because comment workflows only start from the default branch; then comment @claude with a request on a pull request.
Safety: write only that one file, only inside this folder. Don't run git or gh, don't install anything, don't run any network command, and never ask for, print or write an API key, password or token: the key goes only into GitHub's secret field, typed by me.
Output: the file's path and text, the plain-words permission notes, and the checklist of hand steps.
