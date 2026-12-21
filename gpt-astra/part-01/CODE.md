# Full code: ChatGPT Dots on Plus: How to Set Up Your First Dot

The checklist the build prompt fills in, written from OpenAI's, Anthropic's and GitHub's docs (checked 2026-12-21). Nothing here was run for this video.

### dots-two-routes-checklist.md
```
# ChatGPT dots and your code: two-route setup checklist (facts checked 2026-12-21)

No OpenAI or Anthropic page connects a dot to Claude Code. These are two separate routes, each from its maker's docs.
Lines marked OUR SETUP are our own combination, not documented by either company.

## Your first dot (Plus)
- [ ] I'm on ChatGPT Plus (was $20 a month when checked, Dec 21, 2026), 18 or over, in a supported region.
      OpenAI's help page includes the EEA, the UK and Switzerland. Plus is still "rolling out gradually".
- [ ] Opened Dots: phone app (Dot tab, or Dots in the sidebar), the desktop app, or chatgpt.com/dots in a desktop browser.
      Not in a phone's browser: "Dots aren't supported on mobile web."
- [ ] Named it and chose a character or a pet (change later: select it, then the pencil icon).
- [ ] Connected one or two plugins (email, calendar or files). Mobile: Customize > Plugins to disconnect.
- [ ] It introduced itself.
- [ ] Set what it may do alone in custom instructions (mobile: Customize > Behavior).
- [ ] I know where Activity is (tasks that need my input). No phone alert for dot approvals is documented.
      "Asking for a draft doesn't authorize sending it."
- [ ] Pause: profile > more options (•••) > Pause. Delete: profile > more options (•••) > Delete > Delete. Neither undoes what it already did.
- [ ] Other ways to reach it on Plus: Slack (connect from ChatGPT on desktop) and the dot's own email address (rolling out to Plus from Dec 15). Texting: Pro beta only.

## Both routes: protect main first
- [ ] Protected the main branch on GitHub (Settings > Branches): ticked "Require a pull request before merging" and "Do not allow bypassing the above settings".
      Without "Do not allow bypassing", the rule doesn't apply to the repo's admins (my own login). "Require approvals" is optional: working alone, leave it off so I can merge my own pull request after reviewing it.
      Private repo: protected branches need a paid GitHub plan (GitHub Pro or Team). Public repos on GitHub Free have them (docs.github.com/en/get-started/learning-about-github/githubs-plans).
- [ ] No key, password or token is ever typed into a dot conversation, a commit or a file in the repo.

## Route 1: the dot codes through Codex
- [ ] In Codex (web or desktop app): new task > Work in > Cloud > Select environment > Create environment. Picked the repo; connected GitHub when asked.
      Codex Cloud is for eligible Plus, all Pro tiers, Business, Enterprise, Healthcare and Education accounts (not Free or Go).
- [ ] Optional, my own machine: connected this computer once from the dot's profile; it stays online with the ChatGPT desktop app open.
      Connecting the computer to Codex alone doesn't give the dot access. (Desktop app: dot's profile > Computers > Allow access.)
- [ ] From the phone: asked the dot for the change; answered its approval requests inside the task; watched Activity.
- [ ] Codex opens a draft pull request only if I allow it. I review it and merge it myself.
- [ ] Cost on Plus: tasks the dot starts in ChatGPT Work or Codex count toward my usage limits for those tools (OpenAI's help page).
- [ ] Also documented, not in the video: Codex remote connections from the ChatGPT iOS app to a connected Mac or Windows computer
      (learn.chatgpt.com/docs/remote-connections; set up from the desktop app, not the Codex CLI or IDE extension; no plan named).

## Route 2: keep Claude Code
- [ ] Remote Control: typed /remote-control (or /rc) in the Claude Code panel in VS Code. Computer stays on, VS Code stays open.
      Plans: Pro, Max, Ultra, Team and Enterprise (Team and Enterprise: an Owner turns on the Remote Control toggle first). API keys are not supported.
- [ ] /config, in Claude Code in a terminal: turned on "Push when actions required" (and "Push when Claude decides" if I want it). Pushes come while Remote Control is on.
- [ ] Laptop shut: start a cloud session from the Code tab in the Claude app (Pro, Max, Ultra, Team; Enterprise seats with Claude Code).
      It needs GitHub access through the Claude GitHub App or /web-setup, and counts toward my plan's usage limits.
      On Windows, a cloud session connected to my computer runs commands without a sandbox: add deny rules in ~/.claude/settings.json.
- [ ] GitHub Action: ran /install-github-app in Claude Code (github.com only, admin access needed).
      The key is saved as a repository secret (ANTHROPIC_API_KEY or CLAUDE_CODE_OAUTH_TOKEN), never in the repo.
- [ ] Opened an issue with @claude in its title or body; the Action can make the change and open a pull request.
      The person who triggers it needs write access; bots are rejected unless listed in allowed_bots.
- [ ] Reviewed the pull request in GitHub Mobile, and merged only after that review.
- [ ] Also documented, not in the video: cloud scheduled tasks (research preview; branches start with claude/), and channels
      (research preview; Telegram, Discord and iMessage; anyone who can reply through the channel can approve tool use).

## Where the dot fits in Route 2 (OUR SETUP)
- [ ] Talked the change through with my dot on the phone, then copied its plan into the Claude session or the GitHub issue myself.
- [ ] The dot never holds a key or token, and never merges anything.

## Not documented (don't rely on these)
- A dot opening issues or pull requests through ChatGPT's GitHub app (OpenAI says that app only views code).
- A dot typing into, starting or controlling Claude Code or VS Code.
- Any official link between a dot and Claude Code, the Claude GitHub Action or Claude's scheduled tasks.
- A dot reaching my computer while it's asleep, offline, or without the ChatGPT app open.
- Texting a dot on Plus.
```
