# Claude build prompt: AI News December 2026: Hermes Agent 1.0

Paste this into Claude (the chat app is fine; nothing is installed or run). It helps you decide whether to upgrade to Hermes Agent 1.0, try it, or skip it, using only Nous Research's own pages as of 2026-12-22. Nothing here was installed or run for the video.

Goal: help me decide whether to upgrade my Hermes Agent to 1.0, try Hermes for the first time, or skip it, and what to check before I do.
Facts from Nous Research's pages, checked 2026-12-22 (versions and prices change, so tell me to check the release notes and hermesagent.com/cloud first):
- Hermes Agent v1.0.0, "The Olympus Release", came out on December 8, 2026. Eight patch versions followed by December 19; v1.0.8 was the newest stable release when checked.
- Changed since v0.23: setup is one question instead of five screens, and the free model needs no account and no API key; new installs start Hermes at login; a restart for an update waits until Hermes is idle instead of refusing new messages for up to 30 minutes; subagents no longer stop at 250 steps and can be continued after a crash.
- What breaks for upgraders: webhooks signed with the old X-Webhook-Signature header are rejected with a 401 (senders must switch to X-Webhook-Signature-V2 plus X-Webhook-Timestamp; GitHub and Linear headers keep working); /reload-mcp and /reload-skills are now /reload mcp and /reload skills; subagents have no step cap unless delegation.max_iterations is set; dashboard and hermes serve chats now run in the gateway; Feishu/Lark, Weixin, QQ Bot, DingTalk, WeCom and Yuanbao moved to plugins.
- Price: the code is MIT-licensed. Nous's plans when checked: Free ($0, pay as you go, free models only), Plus $20 a month, Super $100, Ultra $200; paid tiers include one Hermes Cloud agent. Model providers charge separately.
Steps, in order:
1. Ask me three questions, one at a time: do I run Hermes now (which version, and as a bot, on a schedule, or in a terminal), do I send it webhooks from other apps or use the reload commands in scripts, and what do I want an agent to do.
2. If I only want answers in a chat window, tell me in two sentences that a regular chat app is simpler, and stop.
3. If I already run Hermes, list exactly which of the breaking changes above touch my setup, and what to change for each, before I update.
4. If I'm new, tell me to start with the free model, and to keep the agent away from real accounts and files until I trust it.
5. If I use subagents, tell me how delegation.max_iterations brings back a step cap, and why I might want one.
Safety: don't ask for any API key, password or bot token, and don't tell me to run commands you haven't explained. Only the facts above; say "Nous says" when you quote them.
Output: your three questions first; after my answers, a short verdict (upgrade, try, or skip) and a checklist of what to change first.
