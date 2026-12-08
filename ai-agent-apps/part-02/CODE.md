# Full code: Genspark AI Tutorial: Super Agent and AI Workspace 6.0 for Beginners

The practice prompt and the step-by-step sheet, written from Genspark's help pages (checked 2026-12-08). They were written from the docs, not run for this video.

### 1. TASK-PROMPT.md
```
# Paste this into Super Agent's chat box on the Genspark home page, after you sign in. Leave these lines starting with # out.
# Before you send it: click +, make sure Dedicated cloud computer is switched on (most free accounts start with it off), and pick Standard, not Ultra.
# The sales table is made up for this video and is part of the prompt, so there's no file to upload. It touches none of your accounts.
# On a free account you can open the result in Genspark; downloading needs a paid plan.
# Written from Genspark's help pages, checked 2026-12-08, not run. Standard typically uses 10-60 credits per message.
# To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files.
# On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Goal: turn the made-up sales table below into a short report with one chart.
About the data (invented): monthly sales for Sample Shop, a small online shop, in US dollars.

Month,Candles,Mugs,Notebooks
January,1200,800,450
February,1100,950,500
March,1350,700,620
April,1500,650,780
May,1450,900,810
June,1700,1000,760

Steps, in order:
1. Read only the table above. Don't search the web, and don't use any of my connectors, files or accounts.
2. Finding first: in two sentences, say which product changed most from January to June, and by how much.
3. Then one chart: a line chart of each product by month.
4. Then a small table next to the chart with each product's January total, June total and the change.
5. Put it in a one-page report, tell me which file it's in, then stop.
Rules: don't make any images, video or music beyond the one chart, don't send, post, buy or delete anything, and never ask me for a password or a payment detail.
Reminder for me: check two numbers by hand against the table before I use the report.
```

### 2. genspark-first-job.md
```
# Genspark Super Agent: your first job, step by step (facts checked 2026-12-08, from Genspark's own pages)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## What Super Agent is
- "Super Agent takes a whole job. You describe the finished thing and add the files. It plans the steps, runs them on a cloud computer, and hands back files you can open: a report, a deck, a spreadsheet, a working page, a set of images. A long job can run for up to 2 hours, and it keeps going after you close the tab." https://www.genspark.ai/helpcenter/super-agent
- Two modes: "New Super Agent gives each project its own cloud computer. Classic is the original mode, with no cloud computer behind it." https://www.genspark.ai/helpcenter/super-agent

## Your first job
- [ ] 1. "Open the Genspark home page and click the chat box, or go to Agents → General → Super Agent." The switch is only on the home page.
- [ ] 2. "Click + in the composer." "On a paid plan the switch is already on, so check it; on a free account, turn it on." The first row is "Dedicated cloud computer", "the switch that used to be labeled New Super Agent".
- [ ] 3. "Set the tier with the Standard and Ultra buttons in the + menu: Standard for most work, Ultra when the job needs more. It opens on your last tier, so check it." For the practice job: Standard.
- [ ] 4. Write the brief: "the output you want, the files to use, and the constraint that matters, such as length, audience or format." Paste TASK-PROMPT.md.
- [ ] 5. "Send it. The plan is a list of steps in the chat, and the work in progress shows in the right pane."
- [ ] 6. "When it finishes, the chat shows {n} FILES PRODUCED, with one card per file. A card carries Open or Download".
- [ ] 7. Free accounts: "Free accounts can't download or export files. Downloading and exporting need a paid plan." https://www.genspark.ai/helpcenter/membership-plans
- [ ] 8. Check two numbers by hand: "Check two numbers by hand before you use the result in a deck." (the "Analyze a spreadsheet" recipe)

## What credits cost (as checked on 2026-12-08)
- Per message: "Standard: typically 10–60 credits/msg." "Ultra: typically 50–500 credits/msg." "Long chats, retries and big files cost more than the range suggests." https://www.genspark.ai/helpcenter/super-agent
- Ultra's window: "Ultra uses roughly 3× more credits per turn than the default Standard tier." https://www.genspark.ai/helpcenter/super-agent
- "New images, video and music are confirm-first." "A text job's cost shows after the turn, in the credit history." https://www.genspark.ai/helpcenter/super-agent
- Free: "$0", "100 / day, up to a lifetime limit" (no number is stated). "It expires exactly 24 hours after it was granted, not at midnight." "A day without a visit is skipped and isn't made up later." https://www.genspark.ai/helpcenter/membership-plans ; https://www.genspark.ai/helpcenter/credits-guide
- A free account "needs a minimum credit balance to start a turn" and has no Free Quota. https://www.genspark.ai/helpcenter/membership-plans
- Plus: "$24.99 / month", or "$19.99 / month, billed annually at $239.99 / year"; credits "From 10,000, with higher tiers". https://www.genspark.ai/helpcenter/membership-plans
- Pro: "$249.99 / month", or "$199.99 / month, billed annually at $2,399.99 / year"; "From 125,000, with higher tiers". https://www.genspark.ai/helpcenter/membership-plans
- "Free Quota is a weekly balance included with Plus and Pro." It covers Standard mode in Super Agent and other agents; "Ultra bills credits, and video and music always do." https://www.genspark.ai/helpcenter/membership-plans ; https://www.genspark.ai/helpcenter/super-agent
- AI Chat and AI Image: members who subscribed before September 18, 2026 keep "current unlimited AI Chat and AI Image usage" "within the same 5-hour session window", "unchanged through December 31, 2026". https://www.genspark.ai/helpcenter/membership-plans
- "Model lineups and prices change frequently — check the live pricing inside Genspark." https://www.genspark.ai/helpcenter/credits-guide
- Genspark doesn't publish a fixed price per job. Any "jobs a day" figure is your own arithmetic.

## Connectors and safety
- Meta Ads: "Review ad accounts, campaigns, ad sets, creative and performance insights, and create or change campaigns, ads and audiences. Changes can start or increase ad spend." https://www.genspark.ai/helpcenter/connectors-and-integrations
- "MCP connections don't have a blanket read-only guarantee. Check provider scopes, account roles, resource access, and server tools." https://www.genspark.ai/helpcenter/connectors-and-integrations
- Start with a task that doesn't touch your accounts.

## Privacy
- "Your Personal Data may be stored and processed in the United States". "Your data will be stored on Microsoft Azure". Inputs "may be transmitted to third-party AI service providers for processing"; "Our primary AI service providers include OpenAI, Anthropic, Google, xAI, and ElevenLabs." (Privacy Policy, last updated July 24, 2026) https://www.genspark.ai/privacy
- Team and Enterprise: "Both plans are automatically opted out of model training". No training opt-out for individual plans was found: check the privacy policy for your plan. https://www.genspark.ai/helpcenter/team-enterprise-plans
- Don't paste anything your employer's rules say to keep private.
```
