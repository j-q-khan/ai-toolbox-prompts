# Full code: Google Antigravity Free Plan: Limits, Models and What Pro Adds

The dated Free plan sheet and the quota checklist, written for this video from Google's own pages (checked 2026-11-28). Nothing was downloaded, installed or run for this video. To keep a copy: paste it into Notepad and save it with the box called Save as type set to All files, using the file name in its heading; on a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

### free-plan-sheet.md
```
# Google Antigravity: what the Free plan gives (checked 2026-11-28)

Every line in quotation marks is Google's own wording, copied from the page named after it on 2026-11-28.
Google changes plans, limits and models often: open the source page and check the date before you rely on a line.

## The Free plan
- "For Individuals" / "$0/month" (antigravity.google/pricing)
- "Experience Antigravity without a subscription plan" (antigravity.google/pricing)
- "Baseline agent quota refreshed weekly" (antigravity.google/pricing)
- "Free and Google AI Plus users (not on Google AI Pro or Ultra plans) receive the following benefits:" "A meaningful quota, refreshed weekly" and "A weekly rate limit" (antigravity.google/docs/plans)
- "Personal Google Accounts (…) can use Google Antigravity on any plan, including the free tier." (antigravity.google/docs/faq)
- "Google Workspace plans don't include Antigravity plans or higher rate limits." (antigravity.google/docs/plans)

## Why there's no fixed number
- "The baseline rate limits are primarily determined by available capacity and exist to prevent abuse." (antigravity.google/docs/plans)
- "the rate limits correlate with the amount of work done by the agent, which can differ from prompt to prompt. As a result, you receive more prompts when your tasks are straightforward and the agent can complete the work quickly, while more complex tasks consume more quota." (antigravity.google/docs/plans)
- "Usage limits for this service are subject to modification." (antigravity.google/docs/plans)

## The model
- "Gemini 4 Hydrogen is available on all plans and is the default model for Free, Google AI Plus, and standard Google AI Pro trial accounts." (antigravity.google/docs/models)
- Thinking levels: "Low, Medium (default), and High"; "Gemini 4 Neon and Gemini 4 Hydrogen add a fourth level labeled Extra" (antigravity.google/docs/models)
- For today's full list on your plan, open "the model selector menu under the conversation prompt box" (antigravity.google/docs/models)

## What Google AI Pro and Ultra add
- Google AI Pro: "Generous agent quota refreshed every 5 hours and higher weekly limits" (antigravity.google/pricing)
- Paid Google AI Pro: "A high, generous quota, refreshed every five hours until the weekly limit is reached" and "A higher weekly rate limit" (antigravity.google/docs/plans)
- Google AI Ultra: "The highest, most generous quota, refreshed every five hours" and "The highest weekly rate limits" (antigravity.google/docs/plans)
- Gemini 4 Neon, Gemini 4 Carbon and Orchestrator: "Available with paid Google AI Pro plans or on trial with eligible premium devices." "Gemini 4 Neon isn't available on Free and Plus plans." (antigravity.google/docs/models)
- "Free trials may receive lower quota entitlements and more limited model availability depending on capacity." (antigravity.google/pricing)

## Prices (Google's own page, United States, checked 2026-11-28)
- gemini.google/subscriptions: Google AI Plus "$4.99/ month"; Google AI Pro "$19.99/ month"; Google AI Ultra "Starting at:" "$99.99/ month". Prices differ by country: pick yours on that page.
- antigravity.google/pricing shows no price for Google AI Pro or Ultra.
- Business: "Standard/Plus plans starting at $30 USD per seat per month" (Gemini Enterprise, antigravity.google/pricing)

Sources: antigravity.google/pricing ; antigravity.google/docs/plans ; antigravity.google/docs/models ; antigravity.google/docs/faq ; gemini.google/subscriptions
```

### quota-checklist.md
```
# Google Antigravity: when your quota runs out, a checklist (facts checked 2026-11-28 on antigravity.google)

The App ships new versions several times a week. Before you rely on a line, open its source and check the date.

## 1. See it coming
- [ ] Settings (bottom of the left sidebar), then Models: "View model quota" (docs/settings). "You can view baseline quota usage across models on the Settings page." (docs/plans)
- [ ] The model menu under the message box: the View Usage panel and the quota reset time (changelog, App v2.27.0 and v2.14.0)

## 2. It ran out on the Free plan
- [ ] Running out happens model by model: "Once you exhaust the baseline quota for a particular model" (docs/plans)
- [ ] Free refreshes weekly: "A meaningful quota, refreshed weekly" (docs/plans)
- [ ] Credits for overage are for Google AI Pro and Ultra only: "Users on Google AI Pro or Ultra plans can use purchased AI credits … for additional overage usage above the baseline quota." (docs/plans)
- [ ] So on Free: wait for the weekly refresh, or move to a paid plan ("Free or Google AI Plus users: Subscribe to a paid Google AI Pro or Google AI Ultra plan on Google One." docs/faq)
- [ ] Google lists Google AI Plus in the same group as Free, with the same "A meaningful quota, refreshed weekly" and "A weekly rate limit" ("Free and Google AI Plus users", docs/plans), so it isn't the plan to buy for more Antigravity quota

## 3. If you're on Google AI Pro or Ultra
- [ ] Check Settings, then Models, the AI Credit Overages setting
- [ ] "Never: Never use AI credits automatically; wait until the baseline quota refreshes before using this model further." (docs/plans)
- [ ] "Always: Always use AI credits when the baseline quota is exhausted (automatically switches back to using the baseline quota once it refreshes)." (docs/plans)
- [ ] A Pro trial isn't paid Pro: "Free trials may receive lower quota entitlements and more limited model availability depending on capacity." (pricing)

## 4. Make the next week go further
- [ ] One clear, small job at a time: "you receive more prompts when your tasks are straightforward" (docs/plans)
- [ ] Keep the context clean: "clean context makes replies faster, more accurate, and lighter on quota" (docs/learn/context-and-tokens)
- [ ] Point the agent at one file instead of pasting a whole folder: "Let the agent search and read files on demand instead of pasting whole folders." (docs/learn/context-and-tokens)
- [ ] Something unrelated? New Conversation: "Starts a clean thread with empty history." (docs/learn/context-and-tokens)
- [ ] A long conversation? Type /compact in the message box, then what to keep, and press Enter: "Summarizes earlier turns into a checkpoint and continues with your focus." (docs/learn/context-and-tokens). On its own, /compact compacts and stops (docs/commands/compact, App v2.21.0 or later)
- [ ] Before picking a thinking level, hover the thinking menu: "a tooltip explaining latency and quota tradeoffs" (changelog, App v2.34.0)

Sources: antigravity.google/docs/plans ; antigravity.google/docs/settings ; antigravity.google/docs/faq ; antigravity.google/pricing ; antigravity.google/docs/learn/context-and-tokens ; antigravity.google/docs/commands/compact ; antigravity.google/docs/changelog
```
