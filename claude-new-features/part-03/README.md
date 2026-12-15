# Claude New Features, Part 3: Claude Managed Agents

Files for the video "Claude Managed Agents: What They Are, How to Start One, and What It Costs", Part 3 of the Claude New Features series. Checked 2026-12-15 against Anthropic's own docs and pricing pages; nothing was signed up for, signed in to, installed or run for the video.

- `managed-agent-quickstart.md`: what Managed Agents is and its four pieces in Anthropic's words, what you need, the quickest start in Claude Code (`/claude-api managed-agents-onboard`), the price on the Claude API when checked, and the quickstart's requests by hand, with a session budget. The requests are **written from the docs, not run**, and use the docs' placeholder key `sk-ant-...`: put your own key in your own terminal, never in a file.
- `BUILD-PROMPT.md`: a prompt for Claude Code that fetches the docs today, asks what you want the agent to do and the most you'll spend on one session, writes the requests into one file, and runs each only after you type yes. It never prints or saves your key.
- `SOURCES.md` (added when the video is built): every page the video's facts come from, with the date checked.

Each request uses your Claude API credits. The Claude API has no free tier. Prices, steps and the beta change: if a line here doesn't match the page, the page wins.

Not affiliated with Anthropic.
