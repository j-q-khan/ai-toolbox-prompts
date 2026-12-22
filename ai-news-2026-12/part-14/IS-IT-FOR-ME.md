# Hermes Agent 1.0: is it for me? (facts checked 2026-12-22, Nous Research's own pages only)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## What it is
- [ ] Hermes Agent v1.0.0, "The Olympus Release", from Nous Research, released December 8, 2026. Nous calls it "an agent you can leave running".
- [ ] Eight patch versions followed, v1.0.1 (December 10) to v1.0.8 (December 19). v1.0.8 was the newest stable release when checked on December 22, 2026. Check the releases page before you update: https://github.com/NousResearch/hermes-agent/releases

## What changed since v0.23 (Nous says)
- [ ] Setup is one question instead of five screens. The free model needs no account and no API key.
- [ ] New installs start Hermes at login (opt out in setup or Settings, System, Startup).
- [ ] A restart for an update waits until your work is done, instead of refusing new messages for up to 30 minutes.
- [ ] Subagents no longer stop at 250 steps, and one stopped by a restart, crash or usage limit can be continued.
- [ ] Desktop and the Webapp have a redesigned layout; the classic layout is one switch away under Settings, Appearance.

## I run Hermes already: check before updating
- [ ] Webhooks from other apps: the old X-Webhook-Signature header is now rejected with a 401. Switch senders to X-Webhook-Signature-V2 plus X-Webhook-Timestamp. GitHub and Linear signature headers keep working.
- [ ] Scripts or habits using /reload-mcp or /reload-skills: they are now /reload mcp and /reload skills (the old names reply with the new spelling).
- [ ] Subagents: no step cap by default. Set delegation.max_iterations to bring one back.
- [ ] Dashboard or hermes serve: chats now run in the profile's gateway (dashboard.sessions: legacy keeps the old behaviour).
- [ ] Feishu/Lark, Weixin, QQ Bot, DingTalk, WeCom or Yuanbao: moved out of core into plugins.
- [ ] The browser tool: Chromium is no longer bundled; the first browser task downloads it (about 200 MB).

## I'm new
- [ ] Start with the free model, and keep the agent away from real accounts and files until you trust it.
- [ ] Only want answers in a chat window? A regular chat app is simpler.

## The price (was, when checked 2026-12-22)
- [ ] The code is MIT-licensed. You pay whichever model provider you use.
- [ ] Nous's plans: Free ($0, pay as you go, free models only), Plus $20 a month, Super $100 a month, Ultra $200 a month. Paid tiers include one Hermes Cloud agent. A Cloud agent needs "$2 minimum in credits, or an active subscription". Check https://hermesagent.com/cloud first.

Sources: github.com/NousResearch/hermes-agent/releases/tag/v1.0.0 ; github.com/NousResearch/hermes-agent/releases ; github.com/NousResearch/hermes-agent/blob/main/LICENSE ; hermesagent.com/cloud
