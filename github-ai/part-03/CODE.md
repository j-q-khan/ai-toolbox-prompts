# Full code: GitHub Claude Code Setup: Let Claude Open and Fix Pull Requests on Your Repo

This video's files, written from Anthropic's docs and the GitHub CLI manual (checked 2026-12-05), not run. Use a throwaway public repo with nothing private in it.

### 1. claude-code-github-checklist.md
```
# Claude Code with GitHub: every command, on a throwaway repo (checked 2026-12-05)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## 1. Sign in to GitHub from your terminal
- [ ] Claude Code installed and signed in. It wasn't on Claude's Free plan when checked, 2026-12-05 (claude.com/pricing).
- [ ] Install the GitHub CLI from https://cli.github.com
- [ ] In your terminal: gh auth login. Pick GitHub.com when it asks, then type the one-time code it shows into the page it opens in your browser.
- [ ] Never paste a token into a file, a chat or a repo.

## 2. Let Claude open a pull request
- [ ] gh repo clone YOUR_USERNAME/test-todo-app
- [ ] cd test-todo-app
- [ ] claude
- [ ] Ask: make a branch called add-todo-list, add a short to-do section to README.md, commit it, and create a pr for my changes.
- [ ] Review the pull request on GitHub (its Files changed tab) before you rely on it.

## 3. Install the Claude GitHub App (no workflows yet)
- [ ] In Claude Code, in the repo folder: /install-github-app (github.com repos only; you need admin access).
- [ ] In the browser: Only select repositories, pick test-todo-app in the Select repositories dropdown, then Install at the bottom. The app asks for its full permission set; GitHub doesn't let you accept a subset.
- [ ] Back in Claude Code, in your terminal, press Enter.
- [ ] Decline the GitHub Actions workflow setup for now (Part 4 covers it).

## 4. Or do it from the browser (Claude Code in the cloud)
- [ ] Pro, Max, Ultra or Team plan, or an Enterprise seat that includes cloud sessions (checked 2026-12-05).
- [ ] Go to https://claude.ai/code, sign in, connect GitHub when asked.
- [ ] Repository selector (below the input box): test-todo-app. Describe the task and name the file.
- [ ] Changes card: click the line counts to check the diff, then Create PR (right-click it for Create draft PR).

## 5. Let Claude fix its own pull request
- [ ] Before you start: does this repo run any automation when someone comments? Claude's replies can trigger it.
- [ ] On the pull request's branch, in Claude Code: /autofix-pr (or, in a cloud session, the ⋮ menu next to the pull request on the Changes card, then Auto-fix)
- [ ] On GitHub, open the pull request's Files changed tab, hover over a line, click the blue comment icon, type your review comment (for example: make the heading clearer) and click Comment.
- [ ] Claude makes clear fixes, pushes them and explains in the session; it asks you first when a comment could mean two things.
- [ ] Its replies on GitHub show under your username, labelled as coming from Claude Code.
- [ ] To stop: turn off Auto-fix in the pull request's menu on the Changes card, or tell Claude to stop watching the pull request.

## 6. Check it worked
- [ ] The pull request's Files changed tab shows Claude's fix. Not there? Look in the session for a question.
- [ ] Back to the session later: claude --from-pr YOUR_PR_NUMBER

Sources: code.claude.com/docs (Common workflows; Claude Code GitHub Actions; Use Claude Code in the cloud; cloud quickstart) ; cli.github.com/manual ; docs.github.com (Installing a GitHub App) ; claude.com/pricing
```

### 2. pull-request-template.md
```
## What this changes
(One or two sentences: what changed and why.)

## How I checked it
- [ ] I looked at every line under Files changed.
- [ ] Nothing private, and no password, key or token, is in this change.

## Made with Claude Code
- [ ] Claude Code wrote some or all of this change, and a person reviewed it before merging.

Fixes #YOUR_ISSUE_NUMBER
```
