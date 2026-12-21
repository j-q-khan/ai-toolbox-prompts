# Claude build prompt: ChatGPT Dots on Plus, How to Set Up Your First Dot (ChatGPT 6.3 Astra, Part 1)

Paste this into Claude Code, started inside the repo you want to set up (or into a Claude chat with the checklist pasted in). It walks you through the safe parts of the two-route checklist for your repo, one step at a time, and changes nothing until you agree. Written from OpenAI's, Anthropic's and GitHub's docs, checked 2026-12-21. Nothing here was run for the video.

Goal: help me set up the safe lanes in this checklist for my repo, so I can keep working on it from my phone, with every change arriving as a pull request I review.
Steps, in order:
1. Ask me which route I want: Route 1 (my ChatGPT dot hands the work to Codex) or Route 2 (I keep using Claude Code). Explain the difference in two sentences, and say that no OpenAI or Anthropic page connects a dot to Claude Code.
2. Look at this repo's git remote and tell me the GitHub owner and repo name. Don't push, commit or change anything.
3. Whichever route I pick, walk me through protecting the main branch on GitHub (Settings > Branches): "Require a pull request before merging" and "Do not allow bypassing the above settings", so every change, mine included, reaches main through a pull request; explain that "Require approvals" is optional and that, working alone, I should leave it off so I can still merge my own pull request, and that protected branches on a private repo need a paid GitHub plan (GitHub Pro or Team). Give me the clicks in GitHub's settings to do myself. Don't change any setting yourself.
4. If I picked Route 1: list the Codex steps (Work in, Cloud, Select environment, Create environment, connect GitHub when asked) and remind me that on Plus, Codex tasks my dot starts count toward my Codex usage limits. Stop there: Codex and the dot are set up in ChatGPT, not here.
5. If I picked Route 2: explain /remote-control (computer on, VS Code open), cloud sessions from the Code tab in the Claude app, and the GitHub Action. Before suggesting /install-github-app, tell me it needs admin access to the repo and saves the key as a GitHub secret, and wait for me to type yes.
6. Show me how to turn on Push when actions required: run /config in Claude Code in a terminal; while Remote Control is on, it sends pushes to the Claude phone app.
Safety: never write a key, password or token into any file, commit or message. Never merge, force-push, change branch protection, or create a workflow file without my yes to that exact step. If a step needs a plan I may not have, say so and stop.
Output: my route, the steps done, the steps left for me, and the finished checklist with each line ticked or open.
