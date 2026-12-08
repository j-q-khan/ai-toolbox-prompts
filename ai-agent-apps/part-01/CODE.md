# Full code: Manus AI Tutorial: Run Your First Task With Manus 2.0, and What Credits Cost

The practice prompt and the step-by-step sheet, written from Manus's help pages (checked 2026-12-08). They were written from the docs, not run for this video.

### 1. TASK-PROMPT.md
```
# Paste this into Manus's message box (manus.im, after you sign in). Leave these lines starting with # out.
# Pick the mode Manus 2.0 Lite from the menu at the top before you send it.
# Sample Bakery is invented for this video. The task only uses public websites; it touches none of your accounts.
# If Manus asks you to Take Over for a robot check, do that part yourself. For a login, a code or a payment, stop: this task needs none of those.
# Written from Manus's help pages, checked 2026-12-08, not run. A task's credits depend on its complexity and duration.
# To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files.
# On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Goal: compare five bakery chains for an invented bakery, Sample Bakery, in a one-page slide deck I can check.
About Sample Bakery (made up): a small neighbourhood bakery that sells bread, pastries and coffee, and wants ideas for its menu and prices.
Steps, in order:
1. Pick five well-known bakery or bakery-cafe chains, using only their public websites.
2. For each chain, find what it's known for, its price range for a coffee and a pastry if its website shows prices, and one idea Sample Bakery could learn from it.
3. Make a one-page slide deck: a table with one row per chain and the columns Chain, Known for, Price range, One idea for Sample Bakery, Source link.
4. If a price isn't on the chain's website, write "not listed". Don't guess it.
5. Tell me where the deck is, then stop.
Rules: don't sign in to any website, don't use any of my connectors or accounts, and don't buy, send, post or delete anything. Never ask me for a password or a payment detail. Keep it small: five chains, one page.
Reminder for me: check every price and link in the deck before I use it.
```

### 2. manus-first-task.md
```
# Manus: your first task, step by step (facts checked 2026-12-08, from Manus's own pages)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## What Manus is
- Manus: "Manus is an AI agent that completes work for you. You describe a goal in plain language, and Manus plans the work, does it in its own virtual computer, and delivers the result." https://manus.im/docs/introduction/quickstart
- Ways in: Manus on the web ("Manus does the work in Manus Cloud"); Manus Studio, "the Manus desktop app for macOS and Windows" (download page: "macOS (Apple Silicon) or Windows"); the mobile app; email. https://manus.im/docs/introduction/quickstart ; https://manus.im/docs/features/desktop
- Cloud browser: "Cloud Browser is Manus's dedicated browser environment that runs in the cloud." https://manus.im/docs/features/cloud-browser
- Browser Operator: works in your own browser, "using your existing logins and active tabs"; "You must authorize every session, and you can stop the agent at any time by simply closing the browser tab."; "Chrome and Edge are currently recommended." https://manus.im/docs/features/browser-operator

## Your first task
- [ ] 1. "Go to manus.im and sign in."
- [ ] 2. Choose a mode: "Before you start a task, select a mode from the menu at the top of the task. Each mode is a version of the Manus agent." Modes: Manus 2.0 Max, "A high-performance agent for complex tasks."; Manus 2.0, "A versatile agent for most tasks."; Manus 2.0 Lite, "A lightweight agent for everyday tasks and small edits."; Manus Flex, "Manus with your own model API key." For the practice task: Manus 2.0 Lite.
- [ ] 3. Describe the goal: "Write what you want as the result. Include the topic, the scope, and the output format. A specific request uses fewer credits than a vague one." Paste TASK-PROMPT.md.
- [ ] 4. Let Manus work: "Manus plans the task and runs each step in its sandbox. The sandbox is a virtual computer with internet access and a file system."
- [ ] 5. Take Over if asked: "When Manus encounters complex verifications (SMS codes, CAPTCHA, multi-factor authentication), the system will prompt you to "Take Over" the browser." "Manus doesn't store your passwords." https://manus.im/docs/features/cloud-browser
- [ ] 6. Refine: "To change the result, send a follow-up message in the same task."
- [ ] 7. Check every price and link in the deck before you use it.

## What credits cost (as checked on 2026-12-08)
- Free: "$0/month", "300 credits provided daily", "Supports 1 concurrent task." (one task at a time). Manus's pages differ here: the docs' Plans page says the Free plan has "Limited monthly credits" (https://manus.im/docs/introduction/plans). Check what your own account shows.
- Pro: "Starting from $20/month", "Starting from 4,000 credits per month"; or "Starting from $40/month", "Starting from 8,000 credits per month"; "Supports 20 concurrent tasks".
- Team: "Starting from $20 per seat/month". Pro and Team: "Enjoy a 17% discount with annual billing".
- The help article says: "Everything is subject to what is displayed on the actual pricing page." https://help.manus.im/en/articles/11711111-what-is-the-current-membership-pricing-for-manus
- How tasks spend credits: "The specific credits consumption for a task is determined by its complexity and duration. Credits are only consumed during active task processing - completed tasks and the storage or deployment of their outputs do not consume any credits" https://manus.im/help/credits
- Order credits are used in: "event credits, daily credits, monthly and add-on credits (whichever expires first is used first), and free credits." "Free credits never expire." https://manus.im/help/credits
- Manus doesn't publish a fixed price per task. Any "tasks a day" figure is your own arithmetic: log your tasks with the credit tracker build prompt.

## Connectors and safety
- Connectors: "Manus asks for your approval before it enables a recommended connector." "Manus does not bypass permission controls." https://manus.im/docs/integrations/connectors
- Meta Ads Manager connector: "The Meta Ads Manager connector uses read-only access."; "the connector cannot make changes to your campaigns." https://manus.im/features/meta-ads ; https://manus.im/blog/manus-meta-ads-manager-connector
- Manus Studio permission modes ("Click Permissions in the chat box and select a mode. The default is Approve for me."): "Ask for approval": "Always asks for approval before local actions."; "Approve for me" (default): "Reviews and auto-approves safe local actions." and "It blocks high-risk actions, such as sending private keys to the internet."; "Full access": "Runs local actions without approval." and "Manus shows a warning before you switch." https://manus.im/docs/features/desktop
- Start with a task that doesn't touch your accounts.

## Privacy
- Check Manus's privacy policy for how your data is used: https://manus.im/privacy (its text didn't load for us on 2026-12-08).
- Manus's notice of August 11, 2026: "Our data is stored in the US and Singapore." https://manus.im/blog/a-note-to-our-users
- Don't paste anything your employer's rules say to keep private.
```
