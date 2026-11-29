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
