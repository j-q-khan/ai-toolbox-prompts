# Full code: Claude Code Review on GitHub: Set Up the Claude Code GitHub Action

This video's files, written from Anthropic's and GitHub's docs (checked 2026-12-05), not run. Use a throwaway public repo with nothing private in it, and keep your key only in the repository secret.

### 1. claude.yml
```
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
```

### 2. claude-action-checklist.md
```
# Claude Code GitHub Action: every click, on a throwaway repo (checked 2026-12-05)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## 1. Install the Claude GitHub App
- [ ] You need admin access to the repo (you have it on a repo you made).
- [ ] Go to https://github.com/apps/claude and install it. Choose your account, then Only select repositories, pick your throwaway repo, click Install.
- [ ] The app asks for its full permission list; GitHub doesn't let you accept only part of it. That's why a throwaway repo comes first.

## 2. Save your key as a repository secret
- [ ] Make a Claude API key in the Claude Console: https://platform.claude.com
- [ ] Repo: Settings, then in the Security section of the sidebar, Secrets and variables, then Actions, then the Secrets tab.
- [ ] New repository secret. Name: ANTHROPIC_API_KEY. Secret: paste your key. Add secret.
- [ ] Never put the key in any file, chat or commit.
- [ ] Claude subscription instead (Pro, Max, Ultra, Team or Enterprise, checked 2026-12-05)? Run claude setup-token, save the result as the secret CLAUDE_CODE_OAUTH_TOKEN, and change the workflow's last line to: claude_code_oauth_token: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}

## 3. Add the workflow file on main
- [ ] Code tab, Add file, Create new file. Name box: .github/workflows/claude.yml (each / makes a folder).
- [ ] Paste claude.yml from this folder, unchanged.
- [ ] Commit changes, choose the current branch (main), then Commit changes again in the box that opens: comment workflows only start if the file is on the default branch.

## 4. Ask Claude on a pull request
- [ ] Open a pull request. In the comment box at the bottom, type: @claude please review this pull request and point out any bugs. Then click Comment.
- [ ] Claude replies in a comment on the same pull request and updates it as it works.
- [ ] Watch the run: Actions, then Claude Code in the left sidebar, then the newest run.
- [ ] Only people with write access can start it; bots are turned away unless listed in allowed_bots.
- [ ] Review Claude's changes before merging. A person has the final say.

## 5. Nothing happened?
- [ ] The Claude GitHub App is installed on this repo.
- [ ] Workflows are turned on for the repo.
- [ ] The secret is set, with the exact name.
- [ ] @claude is a whole word, not /claude or @claude-bot.
- [ ] You have write access, and claude.yml is on the main branch.

## 6. What it costs (checked 2026-12-05)
- [ ] GitHub Actions minutes: GitHub's billing page says standard GitHub-hosted runners are free in public repositories; private repos on GitHub Free share $12 USD of included compute a month.
- [ ] Claude API tokens for each run, at the rates on https://claude.com/platform/api (or your subscription, with the subscription secret).
- [ ] Spend less: write specific @claude requests, and set --max-turns in claude_args or a workflow timeout.

## 7. If you also turn on Anthropic's Code Review (Team and Enterprise)
- [ ] Commenting @claude review starts Code Review and this Action. Give the Action its own trigger_phrase, and change '@claude' in the workflow's if line to the same phrase.

Sources: code.claude.com/docs (github-actions; code-review; code-review-pull-requests; code-review-costs) ; docs.github.com (using secrets in GitHub Actions; events that trigger workflows; creating new files; viewing workflow run history; GitHub Actions billing) ; github.com/apps/claude
```
