# Full code: How to Use GitHub with Claude: Repos, Commits and Pull Requests for Beginners (2026)

This video's files, written from GitHub's and Anthropic's docs (checked 2026-12-05), not run. Use a throwaway public repo with nothing private in it.

### 1. github-with-claude-checklist.md
```
# GitHub with Claude: every click, on a throwaway repo (checked 2026-12-05)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## 1. Account and repo
- [ ] Sign up at https://github.com/signup, follow the prompts, verify your email. GitHub Free was $0 when checked, 2026-12-05.
- [ ] Plus icon (top right of any GitHub page), then New repository.
- [ ] Owner: your username. Repository name: test-todo-app.
- [ ] Public: anyone can see it, so nothing private or secret goes in it. Never a password, key or token.
- [ ] Tick the option to add a README. Leave every other setting as it is.
- [ ] Create repository. You should see one file, README.md.

## 2. The issue
- [ ] Issues tab, New issue.
- [ ] Title: Add a to-do list to the README. One sentence below it.
- [ ] Submit new issue. Note its number (#1).

## 3. Claude looks at the repo
- [ ] In Claude, open the GitHub integration's page (https://claude.ai/customize/connectors/integration-github) and click Connect (or Add). Say yes on GitHub.
- [ ] New chat: + at the lower left of the message box, Add from GitHub, pick test-todo-app, Add repository.
- [ ] Ask it to explain the repo and write a short to-do list section (prompt 1 in the description).
- [ ] Remember: Claude sees file names and what's in them, not issues, commits or pull requests, and it can't change the repo.

## 4. Edit on a branch and commit
- [ ] Branch menu above the file list (it says main). Type add-todo-list. Click Create branch.
- [ ] Click README.md, then the pencil (Edit file). Paste Claude's section at the bottom. Preview.
- [ ] Ask Claude for a one-line commit message (prompt 2).
- [ ] Commit changes..., paste the message, check the branch is add-todo-list, not main. Commit changes.

## 5. Pull request and merge
- [ ] Repo main page, yellow banner: Compare & pull request. Base: main. Compare: add-todo-list.
- [ ] Ask Claude for a title and description (prompt 3). Last line of the description: Fixes #1
- [ ] Create Pull Request. Check the lines under Files changed.
- [ ] Merge pull request, then Confirm merge. Delete the branch if you like.
- [ ] Issues tab: issue #1 is now marked done.

## 6. Check it worked
- [ ] Code tab, on main: the README shows the to-do list.
- [ ] Still only on the branch? Go back to the pull request and finish the merge.
- [ ] Not ready to merge next time? Use the Create Pull Request dropdown, Create Draft Pull Request.

Sources: docs.github.com (glossary; creating a repository; creating an issue; Hello World; editing files; creating, merging and linking pull requests) ; claude.com/docs/connectors/github ; github.com/pricing
```

### 2. issue-text.md
```
Title: Add a to-do list to the README

Add a short to-do list section at the bottom of README.md, three items at most, so visitors can see what's planned next.
```

### 3. pull-request-text.md
```
Title: Add a to-do list to the README

Adds a short to-do list section at the bottom of README.md, with three planned items. No other files change.

Fixes #1
```
