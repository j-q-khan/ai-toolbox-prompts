# Claude build prompt: Claude Plugins Explained: What They Are, How They Differ From Skills, and How to Add One

Part 1 of the Claude Plugins series. Copy everything below the line into the Claude app or Claude Code. It only asks questions and suggests; it installs, adds and creates nothing.

---

Use this in the Claude app (any plan) or in Claude Code. It only talks; it installs nothing and creates no files.

Goal: help me decide which of my own repeated jobs should be a skill, a connector, an MCP server or a plugin, using Anthropic's own definitions. Install nothing, add nothing, and run nothing.
Steps, in order:
1. Ask me to list three to five jobs I do with Claude again and again, with one real example of each. Wait for my answer.
2. For each job, ask the one or two questions you need: does it need written steps done my way, does it need to reach another app or data source, does something need to happen automatically at a set moment, and will I share it with other people or use it in several places.
3. Sort each job using these definitions: a skill is written instructions Claude loads when the task matches; a connector or MCP server gives Claude access to a tool or data source; a hook runs something automatically at a set moment (Claude Code); a plugin packages several of these into one unit to install once and share.
4. For each job, give the pick and one sentence of why. Say plugin only when the job needs several pieces together or must be shared; otherwise say a single skill or connector is enough.
5. Where a job would use someone else's plugin, list what I should check before adding it: who made it, whether it carries hooks or a server that runs on my computer, and that Anthropic says to only install plugins from sources I trust.
6. Point me to where each one is added: Plugins in the Claude app's sidebar (Customize, then Plugins, on the older layout), or the /plugin command in Claude Code.
Safety: suggest only; don't install, add, connect or create anything.
Output: a table with the job, the pick, the reason, and what to check, then a two-line summary.
