# Full code: AI Agent for Business: What One Can Really Do for a Small Business, and the First One to Set Up

The task brief and the permission checklist from this video, written from Anthropic's and n8n's own pages (checked 2026-11-30). They're files to keep, not code to run.

### 1. task-brief-morning-orders.txt
```
Every weekday morning, go through the orders inbox
(orders@example.com) for emails from the last 24 hours.
List each new order: name, items, pickup or delivery date.
List each customer question, in one line each.
Put anything about money, refunds or complaints under
Needs you.
Never send, reply, forward or delete anything.
If you can't reach the inbox, say so and stop.

# Pip's Bakery and orders@example.com are made up: swap in your own shop and inbox.
# To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files.
# On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.
# Paste only the first eight lines into Cowork and into the scheduled task's prompt, not these notes.
```

### 2. permission-checklist.md
```
# First business agent: permission checklist (facts checked 2026-11-30)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## The words
- [ ] Agent: a helper, powered by AI, that works through the steps of a job on its own.
- [ ] Connector: a link that lets Claude reach one of your other apps.
- [ ] Permission: what that link is allowed to do.
- [ ] Least access: grant only what the job needs.
- [ ] Approval mode: the rule for when Claude stops and asks you before it acts.
- [ ] Scheduled task: a job Claude runs on a timetable you pick.
- [ ] Seat: one person's place on the plan. Plan minimum: the fewest seats you can pay for.
- [ ] Owner: the person who runs the Team plan.

## 1. The plan
- [ ] Anthropic's consumer terms (the plans for individuals: Free, Pro, Max, Ultra; the copy checked is the European one, effective Oct 8, 2025): "You agree that you will not use our Services for any commercial or business purposes". So business work runs on Claude Team.
- [ ] Claude Team: "For teams of 2 to 150". "Team plans require a minimum of two members."
- [ ] Standard seat, as the pages showed it on 2026-11-30: "$25 per member per month, billed monthly" or "$20 per member per month, billed annually" ("Prices shown are for US customers and exclude applicable taxes."). Check https://claude.com/pricing on the day.
- [ ] Cowork is switched on: "Claude Cowork is on by default, but organization owners can manually disable it." (Organization settings > Cowork > Enable for your organization.)
- [ ] Optional, Owner: Organization settings > Capabilities > turn off "Start new tasks in "Automatically approve" mode" to keep "Manually approve" as the default for new tasks.

## 2. The Owner adds the connector, with least access
- [ ] Organization settings > Connectors > "Browse connectors" (bottom of the page) > Gmail > "Add to your team".
- [ ] The Owner connects their own Gmail first (section 3): "If you don't see any tools to set, connect the service to your own account first."
- [ ] Then the connector's Tools tab ("categorized by type (for example, read-only tools, write/delete tools)"): every tool that only looks = Always allow; every tool that writes or deletes (send, reply, forward, draft, label, filter, spam, trash) = Blocked. Anthropic's own example: "Allow Claude to search and summarize email, but prevent it from sending messages."
- [ ] This applies to everyone on the plan: "individual users can't override it".

## 3. Each person connects their own account (the Owner first)
- [ ] Customize > Connectors > Gmail > Connect > sign in to the business Google account.
- [ ] Google's screen mentions sending: expected. "During authentication, Google's OAuth screen mentions email sending permissions." The Blocked setting stops Claude using them.
- [ ] Sign-in fails on a company Google account? Your Google Workspace admin: admin.google.com > Security > Access and data control > API controls > Manage third-party app access > "Add app" > "OAuth App Name" > search "Claude" > set it as "Trusted". Wait about 15 minutes, then try again.

## 4. The ask-before-acting setting
- [ ] Claude Desktop (Windows or Mac) > select "Cowork" in the message box (no Cowork option? any conversation can take the task).
- [ ] Mode selector > Manual: "Claude pauses and asks for approval for actions." You choose Allow or Deny.
- [ ] Not Auto: it's "rolling out as the default on Pro, Max, Ultra, and Team plans" in the new experience, and its automated check "can miss risky actions".
- [ ] Not Skip: "Only use "Skip" when you completely trust every action, connector, file, app, etc. involved in the task."

## 5. The scheduled task
- [ ] Scheduled (left sidebar) > New task (upper right) > Set up manually.
- [ ] Task name: Morning orders summary. Prompt: the task brief. Approval mode: Manual. How often: on weekdays.
- [ ] Folder: leave empty. "If you pick a folder, Require this computer turns on, and the task runs only while your computer is awake and Claude Desktop is open."
- [ ] Without a folder: "Scheduled tasks run remotely, so they run on their cadence even when your computer is asleep or the Claude Desktop app is closed." On Team this needs "Run Cowork in the cloud" (Organization settings > Cowork): "Team plans: on by default. An owner can turn it off any time".
- [ ] Avoid "Always ask" on tools a scheduled task needs: "a scheduled task that uses it may wait for your answer or finish without the tool." Use Blocked for anything that sends.

## 6. Check it worked
- [ ] Scheduled tasks page > the task > Run a task on demand.
- [ ] Open the result and compare it with the inbox yourself: every new order and question listed, nothing sent, nothing deleted.
- [ ] Optional reminder: Settings > Cowork > Global instructions (newer layout: Settings > Your Claude > Instructions for Claude): "Never send, reply or delete anything."

## Working alone? The n8n route (as the pages showed it on 2026-11-30)
- [ ] n8n Starter: "20€ /mo, billed annually", "2.5K workflow executions with unlimited steps", "No credit card required" for the trial. "All plans include unlimited users and workflows", but "Pricing is based on monthly workflow executions". https://n8n.io/pricing/
- [ ] Approval step: "You can require human approval before an AI Agent executes a specific tool." Deny: "The action is canceled and doesn't run." https://docs.n8n.io/advanced-ai/human-in-the-loop-tools/

Sources: anthropic.com/legal/consumer-terms ; claude.com/pricing ; support.claude.com/en/articles/9266767 ; support.claude.com/en/articles/13854387 ; support.claude.com/en/articles/13345190 ; support.claude.com/en/articles/11176164 ; support.claude.com/en/articles/10166901 ; n8n.io/pricing ; docs.n8n.io/advanced-ai/human-in-the-loop-tools
```
