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
