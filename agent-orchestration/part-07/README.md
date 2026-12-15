# Agent Orchestration, Part 7: Parallel Agents in Claude Code

Files for the video "Parallel Agents in Claude Code: One Git Worktree per Agent" (The AI Toolbox).

- `.worktreeinclude`: an example file for an invented small shop that sells handmade mugs. It goes at your repository root. It uses `.gitignore` syntax, and Claude Code copies every file it lists that is also gitignored (here `.env` and `.env.local`) into each new worktree it creates.
- The settings block and the writer subagent are below.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It checks your repo read-only, drafts a `.worktreeinclude`, plans one worktree per agent and changes a file only after you say yes. It starts no agent and creates no worktree.

## Start two agents side by side (example, not run)

In one terminal, at your repository root:
```bash
claude --worktree blue
```
In a second terminal:
```bash
claude --worktree green
```
`-w` is the short form (`claude -w green`). Each one lands in `.claude/worktrees/blue/` or `.claude/worktrees/green/`, on a new branch `worktree-blue` or `worktree-green`. Leave the name out and Claude picks one (the docs' example is `bright-running-fox`). The first time you run Claude Code in a folder, run plain `claude` there once to accept the trust dialog, or `--worktree` exits with an error. Add `.claude/worktrees/` to your `.gitignore` so the copies don't show up as untracked files in your main checkout. The repository needs at least one commit.

## Start from your current work: `.claude/settings.json` (example, not run)

New worktrees branch from your repository's default branch on the remote, usually `main` (`worktree.baseRef` is `"fresh"` by default). Set it to `"head"` to branch from your current local HEAD instead, so the worktree carries your unpushed commits. If no remote is set up, or `origin/HEAD` can't be fetched, Claude Code falls back to your local HEAD anyway. The setting can go in any settings file; merge it into yours rather than replacing the file.

```json
{
  "worktree": {
    "baseRef": "head"
  }
}
```

## A writer that gets its own worktree: `.claude/agents/writer.md` (example, not run)

```markdown
---
name: writer
description: Writes one mug page from a list of facts and saves it in pages/. Use for writing mug pages.
tools: Read, Write
isolation: worktree
---

Write the page for the one mug you're given, from its facts only.
Save it in pages/, named after the mug. Don't publish anything.

Example from "Parallel Agents in Claude Code". The shop is invented.
From Claude Code's docs, 2026-12-15. Not run.
```

`isolation: worktree` runs the subagent "in a temporary git worktree, giving it an isolated copy of the repository", branched like the others from the default branch unless `worktree.baseRef` is `"head"`. If it changes nothing, Claude Code can remove that worktree right away; if it changes files, the worktree stays. **With agent teams switched on**, a named subagent that Claude spawns from the main conversation launches as a teammate instead, and "An `isolation` value in the subagent's frontmatter doesn't prevent it", so it works in your main folder. Agent teams "don't isolate teammates in worktrees": give each teammate different files (our Claude Agents series, Part 3, covers teams).

## What a fresh copy leaves out (Claude Code docs, checked 2026-12-15)

- **Unpushed work:** see `worktree.baseRef` above.
- **Gitignored files:** "A worktree is a fresh checkout, so untracked files like `.env` or `.env.local` from your main repository are not present." List them in `.worktreeinclude`. "Only files that match a pattern and are also gitignored are copied, so tracked files are never duplicated."
- **At exit:** Claude checks the worktree for changed or untracked files and new commits. "Your gitignored files, such as `.env`, don't count, so you can lose them at exit. Copy out files you need before exiting." A clean worktree in an unnamed session is removed with its branch; a named one asks first; one with work in it asks keep or remove. Runs with `-p` aren't cleaned up.
- **Come back later:** `claude --worktree blue --resume` followed by the session ID printed on exit.
- **From a pull request:** `claude --worktree "#1234"` fetches that pull request into `.claude/worktrees/pr-1234` (quote it, so your shell doesn't treat `#` as a comment).
- **Many at once:** `/batch` is a skill that "has Claude split one large change into 5 to 30 worktree-isolated subagents".
- **Cost:** "Running several sessions or subagents at once multiplies token usage." Every subagent "sends its own requests on top of the main conversation's." No prices are given here.

## Plain git, underneath

Claude Code's worktrees are git worktrees. git's own docs: "A git repository can support multiple working trees, allowing you to check out more than one branch at a time." By hand, the same thing from the Claude Code docs:
```bash
git worktree add ../shop-green -b green
cd ../shop-green
claude
```
`git worktree list` shows them all; `git worktree remove ../shop-green` removes one. git won't check out a branch that another worktree already has checked out (unless you force it). A worktree you make with `git worktree add` outside `.claude/worktrees/` isn't cleaned up by Claude Code.

## Five open-source worktree tools (licences checked 2026-12-15 from each repo's LICENSE file, as the GitHub API was rate-limited; none installed or run)

Check each before installing: who makes it, its licence, and what its install step runs. None of them is made by Anthropic.

- Claude Squad (smtg-ai, AGPL-3.0): "a terminal app" that manages several coding agents, Claude Code among them, "in separate workspaces", using tmux and git worktrees. Install: `brew install claude-squad`, or a script piped into bash from its repo (read `install.sh` first). Needs tmux. https://github.com/smtg-ai/claude-squad
- CCManager (Kodai Kabasawa, MIT): "a CLI application for managing multiple AI coding assistant sessions ... across Git worktrees and projects", with `.worktreeinclude` support and no tmux needed. Install: `npm install -g ccmanager` (or `npx ccmanager`). https://github.com/kbwo/ccmanager
- workmux (workmux contributors, MIT): manages "git worktrees and tmux windows as isolated development environments", for "running multiple AI agents in parallel". Install: `brew install raine/workmux/workmux`, `cargo install workmux`, or a script piped into bash (read it first). https://github.com/raine/workmux
- Worktrunk (Maximilian Roos, MIT or Apache-2.0): "a CLI for git worktree management, designed for running AI agents in parallel". Install: `brew install worktrunk && wt config shell install` (the second command adds shell integration to your shell's config). https://github.com/max-sixty/worktrunk
- Parallel Code (Johannes Millan, MIT): a desktop app that runs "coding agents from any vendor in their own worktrees", one branch and worktree per task. Install: a release download for macOS or Linux, or build from source with npm. https://github.com/johannesjo/parallel-code

Not listed: Crystal (deprecated February 2026 in its README), Vibe Kanban (its README says it is "sunsetting"), and container-use ("archived and no longer maintained").

Written from these sources, checked 2026-12-15:
- Claude Code docs, Run parallel sessions with worktrees: https://code.claude.com/docs/en/worktrees
- Claude Code docs, Create custom subagents: https://code.claude.com/docs/en/sub-agents
- Claude Code docs, Run agents in parallel: https://code.claude.com/docs/en/agents
- Claude Code docs, Settings reference: https://code.claude.com/docs/en/settings-reference
- Claude Code docs, Manage costs: https://code.claude.com/docs/en/costs
- git docs, git-worktree (last updated in git 2.56.0): https://git-scm.com/docs/git-worktree

The mug shop, its writers, the worktree names and the file contents are our example, not defaults from any tool. Making your first subagent is covered in our Claude Agents series, Part 2; agent teams in Part 3, which also first showed `claude --worktree` and `isolation: worktree`.

Nothing here was run for the video. Not affiliated with Anthropic, the Git project, smtg-ai (Claude Squad), Kodai Kabasawa (CCManager), workmux, Maximilian Roos (Worktrunk) or Johannes Millan (Parallel Code).
