# Full code: GitHub Copilot Agent Tutorial: Assign an Issue and Review Its Pull Request (2026)

This video's files, written from GitHub's docs (checked 2026-12-05), not run. Use a throwaway public repo with nothing private in it.

### 1. copilot-agent-checklist.md
```
# GitHub Copilot cloud agent: every click, on a throwaway repo (checked 2026-12-05)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## 1. Check your plan
- [ ] https://github.com/features/copilot/plans: "Assign work to Copilot and it creates a pull request" was Not included on Free, Included on Pro, Pro+ and Max (checked 2026-12-05).
- [ ] Copilot Pro was $10 USD per user per month, with $15 of monthly AI credits (1 AI credit = $0.01 USD), when checked, 2026-12-05.
- [ ] Work account: your organization's Copilot policies decide whether you get it.
- [ ] Besides AI credits, the agent's computer time draws on your GitHub account's monthly allowance for cloud and Actions compute, "separate from AI credits".

## 2. Write the job down
- [ ] Optional: add AGENTS.md at the top level of the repo (starter in this folder). Never put a password, key or token in it.
- [ ] Issues tab, New issue. One small, well-scoped task, with a "Done when" line. Submit new issue.

## 3. Assign it
- [ ] Open the issue. Right sidebar: Assignees, then Copilot.
- [ ] Assign to Copilot: add an Optional prompt if you like (files to touch, tests to run). Leave the dropdowns as they are.
- [ ] Copilot not in the list? Check your plan, or ask whoever manages your Copilot settings.
- [ ] Other way in: the repo's Agents tab, type the task, Start task.

## 4. Find its work
- [ ] Pull requests tab: a draft pull request from a branch starting with copilot/.
- [ ] Wait for Copilot to request your review.

## 5. Review it
- [ ] Files changed: check every line.
- [ ] Changes needed? Comment on the pull request starting with @copilot. Look for the eyes emoji and "Copilot has started work".
- [ ] Happy with it? If workflows are waiting, click Approve and run workflows at the bottom of the pull request's page.
- [ ] Checks pass? At the bottom of the page, click Ready for review, then Merge pull request, then Confirm merge, yourself.

Sources: docs.github.com (using Copilot cloud agent on GitHub; kick off a task; risks and mitigations; custom instructions support; Copilot billing) ; github.com/features/copilot/plans
```

### 2. AGENTS.md
```
# Notes for coding agents
- Run the tests with: YOUR_TEST_COMMAND (write "none yet" if there are none)
- Keep the existing style; change only what the issue asks.

## About this repo
- test-todo-app is a throwaway practice repo: a README and a simple to-do list page.
- Keep pages plain HTML and CSS; don't add frameworks or new dependencies.

## Rules
- Never add a password, key or token to any file.
- Explain every change in the pull request description, in plain words.
- If the issue is unclear, say what's unclear in the pull request instead of guessing.
```

### 3. issue-for-copilot.md
```
Title: Add a to-do list page

Add a new page, todo.html, at the top level of the repo. It shows a heading "My to-do list" and three example to-do items as a bulleted list. Then add a link to todo.html at the bottom of README.md.

Done when: README.md links to todo.html, and todo.html shows the heading and three items. No other files change.
```

### 4. review-comments.md
```
# Example comments to ask Copilot for changes (post them on Copilot's pull request)

@copilot Please change the heading on todo.html to "My to-do list" exactly, and keep everything else as it is.

@copilot The README link should say "See the to-do list". Please update only that line.

@copilot Please explain in the pull request description which files you changed and why.
```
