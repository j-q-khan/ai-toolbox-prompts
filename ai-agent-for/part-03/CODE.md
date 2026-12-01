# Full code: AI Agent for Email: Sort Your Inbox, Draft Replies and Follow Up, With You in Control

The inbox brief and the checklist from this video, written from Anthropic's, the FTC's and n8n's own pages (checked 2026-11-30). They're files to keep, not code to run.

### 1. inbox-brief-sort-and-draft.txt
```
You're helping Pip's Bakery, a made-up bakery.
Search the inbox for the last 24 hours. If you can't, stop.
Sort each email: New order, Question, Needs me, No reply.
Write a reply to each customer question, up to 5.
Outlook: save each reply as a draft. Gmail: write it here.
Never send, reply, forward or delete anything. No attachments.
Find threads where we sent the last email over 3 days ago.
Write a short, friendly nudge for each, the same way.
Never promise prices, refunds or delivery dates.
Finish with the sorted list, the follow-ups, then each draft.

# Pip's Bakery is made up: swap in your own business once the test works.
# Use a test inbox with practice emails only.
# "Needs me" means anything about money or refunds.
# To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files.
# On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.
# Paste only the first ten lines into Cowork, not these notes.
# For the scheduled follow-up list, which should only look, paste only lines 1, 2 and 7, then add: List them. Don't write anything.
```

### 2. email-checklist.md
```
# Email agent: permission checklist (facts checked 2026-11-30)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## The words
- [ ] Agent: a helper, powered by AI, that works through the steps of a job on its own.
- [ ] Draft: an email that's written and saved but not sent.
- [ ] Connector: a link that lets Claude reach one of your other apps. Owner: the person who runs the Team plan.
- [ ] Write tools: the connector tools that send, create or change things.
- [ ] Tool: one thing Claude can do through a connector. Permission: whether Claude may use it, must ask, or can't.
- [ ] Least access: grant only what the job needs.
- [ ] Approval mode: the rule for when Claude stops and asks you before it acts.
- [ ] Scheduled task: a job Claude runs on a timetable you pick.

## 1. The plan
- [ ] Anthropic's consumer terms (the plans for individuals; the copy checked is the European one, effective Oct 8, 2025): "You agree that you will not use our Services for any commercial or business purposes". So business work runs on Claude Team.
- [ ] Claude Team: "For teams of 2 to 150". "Team plans require a minimum of two members."
- [ ] Standard seat, as the pages showed it on 2026-11-30: "$25 per member per month, billed monthly" or "$20 per member per month, billed annually". Check https://claude.com/pricing on the day.

## 2. A test inbox
- [ ] A new mailbox with a dozen practice emails sent from a second account you own. No real customers until you trust the setup.
- [ ] Claude reaches the account you connect; on Microsoft 365 that includes "shared mailboxes they have delegate access to".

## 3a. Outlook: a Microsoft 365 work account
- [ ] Personal Outlook.com accounts: "Team and Enterprise plans aren't shown this option."
- [ ] Owner: Organization settings, then Connectors, then "+ Add" (top of the page), then "All available", then Microsoft 365, then "Add to your team".
- [ ] A Microsoft Entra Global Administrator gives a one-time consent. If they have a Claude account: Customize, then Connectors, then Microsoft 365, then "Connect", then "Work or school account"; sign in, accept, and tick the box to grant access on behalf of the whole organization. Otherwise it's done in Microsoft Entra (see the help page).
- [ ] Write tools: "Claude can only send, create, or update content if you enable write tools." If your company consented before write tools launched, the admin approves the updated permissions.
- [ ] First test: "Draft an email to myself, but don't send it". Then look in your Drafts folder.
- [ ] No attachments: "Claude can't send, forward, or draft emails with attachments."

## 3b. Gmail
- [ ] Owner: Organization settings, then Connectors, then "Browse connectors" (bottom of the page), then Gmail, then "Add to your team".
- [ ] The Owner connects their own Google account first: "If you don't see any tools to set, connect the service to your own account first."
- [ ] Anthropic's Gmail pages disagree (checked 2026-11-30). Help centre: "Draft emails with proper formatting and context". Docs page: "Claude reads and searches email only; it can't create, send, or modify messages." So this setup has Claude write replies in the task, and you paste them into Gmail.
- [ ] Company Google accounts: if sign-in is blocked, your Google Workspace admin may need to mark Claude as a trusted app (admin.google.com, Security, Access and data control, API controls, Manage third-party app access).

## 4. The Tools tab (Organization settings, then Connectors, then the connector, then Tools)
- [ ] Tools are grouped by type, and drafting and sending can sit in the same write group, so set each tool on its own.
- [ ] Search and look: Always allow.
- [ ] Create or update a draft: Needs approval (Outlook).
- [ ] Every other tool that writes, including send, forward, send a draft, reply, move, label, delete, trash, inbox rules and automatic replies: Blocked.
- [ ] Gmail: every tool that writes: Blocked.
- [ ] "individual users can't override it".

## 5. The ask-before-acting setting
- [ ] Claude on the web or in the desktop app (Windows or Mac), select "Cowork" in the message box (no Cowork option? any conversation can take the task).
- [ ] Mode selector, then Manual: "Claude pauses and asks for approval for actions." You choose Allow or Deny.
- [ ] Not Auto: it's "rolling out as the default on Pro, Max, Ultra, and Team plans".

## 6. The job
- [ ] Paste the inbox brief. Allow each draft after a quick look; Deny anything you didn't expect.
- [ ] Outlook: open Drafts, check the facts, the tone and anything you can't promise, then press Send yourself.
- [ ] Gmail: open the email, click Reply, paste the text from the task, check it, then send it yourself.
- [ ] Gmail answers include citations: open the original email before you paste a reply.
- [ ] Can't save a draft? The Owner sets the draft tool, then disconnect and connect Outlook again under Customize, then Connectors.

## 7. Follow-ups on a schedule
- [ ] Make the follow-up list a scheduled task that only looks: "Scheduled tasks can lose access to tools on Needs approval."
- [ ] Its prompt: lines 1, 2 and 7 of the inbox brief, then "List them. Don't write anything." Ask for the nudges yourself when you sit down.

## 8. No bulk cold email (FTC, CAN-SPAM, quoted 2026-11-30)
- [ ] "Despite its name, the CAN-SPAM Act doesn't apply just to bulk email." "The law makes no exception for business-to-business email."
- [ ] "Don't use false or misleading header information." "Don't use deceptive subject lines." "Identify the message as an ad." "Tell recipients where you're located."
- [ ] "Tell recipients how to opt out of receiving future marketing email from you." "Honor opt-out requests promptly." "Monitor what others are doing on your behalf."
- [ ] "Each separate email in violation of the CAN-SPAM Act is subject to penalties of up to $53,088".

## Working alone? (as the page showed it on 2026-11-30)
- [ ] n8n Starter: "20€ /mo, billed annually". https://n8n.io/pricing/ Its Gmail node can "Create a draft".

Sources: anthropic.com/legal/consumer-terms ; claude.com/pricing ; claude.com/solutions/small-business ; support.claude.com/en/articles/9266767 ; support.claude.com/en/articles/10166901 ; claude.com/docs/connectors/google/gmail ; claude.com/marketplace/connectors/gmail ; support.claude.com/en/articles/12542951 ; support.claude.com/en/articles/15183774 ; support.claude.com/en/articles/11176164 ; support.claude.com/en/articles/13345190 ; ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business ; n8n.io/pricing ; docs.n8n.io Gmail node
```
