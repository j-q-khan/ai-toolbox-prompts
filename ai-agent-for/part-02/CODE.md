# Full code: AI Agent for Social Media: Draft, Approve and Schedule a Week of Posts

The posting brief and the checklist from this video, written from Anthropic's, Buffer's and n8n's own pages (checked 2026-11-30). They're files to keep, not code to run.

### 1. posting-brief-week-of-drafts.txt
```
You're helping Pip's Bakery, a made-up bakery.
First, list my Buffer channels. If you can't, stop.
Write 5 posts, one per weekday, Mon to Fri, per channel.
Mon: new sourdough. Tue: behind the scenes.
Wed: a customer question. Thu: weekend pre-orders.
Fri: our opening hours. Friendly, under 600 characters.
Save every post with saveToDraft set to true.
Never schedule, publish, edit or delete anything.
No prices, discounts or promises in any post.
When you're done, list each draft: channel, day, first line.

# Pip's Bakery is made up: swap in your own business and topics once the test works.
# Use a Buffer account that holds test channels only.
# To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files.
# On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.
# Paste only the first ten lines into Cowork, not these notes.
```

### 2. posting-checklist.md
```
# Social media agent: permission checklist (facts checked 2026-11-30)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## The words
- [ ] Agent: a helper, powered by AI, that works through the steps of a job on its own.
- [ ] Channel: one social account connected to Buffer.
- [ ] Draft: a post that's saved but not scheduled.
- [ ] Connector: a link that lets Claude reach one of your other apps.
- [ ] Tool: one thing Claude can do through a connector. Permission: whether Claude may use it, must ask, or can't.
- [ ] Least access: grant only what the job needs.
- [ ] Approval mode: the rule for when Claude stops and asks you before it acts.
- [ ] Queue: Buffer's list of regular posting times for each channel.
- [ ] Seat: one person's place on the plan. Owner: the person who runs the Team plan.

## 1. The plan
- [ ] Anthropic's consumer terms (the plans for individuals; the copy checked is the European one, effective Oct 8, 2025): "You agree that you will not use our Services for any commercial or business purposes". So business work runs on Claude Team.
- [ ] Claude Team: "For teams of 2 to 150". "Team plans require a minimum of two members."
- [ ] Standard seat, as the pages showed it on 2026-11-30: "$25 per member per month, billed monthly" or "$20 per member per month, billed annually". Check https://claude.com/pricing on the day.

## 2. Buffer, test channels only
- [ ] A Buffer account that holds test channels only: "The connection covers your whole account." "There is no per-organization scoping".
- [ ] Buffer Free, as the page showed it on 2026-11-30: "Free forever", "Connect up to 3 channels", 10 scheduled posts per channel. Drafts: Unlimited on every plan. https://buffer.com/pricing
- [ ] Buffer's own approval workflows ("approving drafts") are on Buffer's Team plan only. This setup doesn't need them: you approve by scheduling each draft yourself.

## 3. The Owner adds the connector, with least access
- [ ] Organization settings > Connectors > "Browse connectors" (bottom of the page) > Buffer > "Add to your team".
- [ ] The Owner connects their own Buffer first: "If you don't see any tools to set, connect the service to your own account first."
- [ ] Buffer's Tools tab:
  - Tools that only look (list_channels, list_posts, get_post, get_account and the other list and get tools) = Always allow.
  - create_post, edit_post, create_idea, and the tag and template tools that create or update = Needs approval.
  - delete_post, delete_post_template, delete_tag = Blocked.
- [ ] Buffer's warning: "Leave the approval prompts on. create_post can publish immediately, and delete_post cannot be undone."
- [ ] This applies to everyone on the plan: "individual users can't override it".

## 4. Each person connects (the Owner first)
- [ ] Claude > Customize > Connectors > Buffer > Connect > sign in to the test Buffer account > approve access.

## 5. The ask-before-acting setting
- [ ] Claude Desktop (Windows or Mac) > select "Cowork" in the message box (no Cowork option? any conversation can take the task).
- [ ] Mode selector > Manual: "Claude pauses and asks for approval for actions." You choose Allow or Deny.
- [ ] Not Auto: it's "rolling out as the default on Pro, Max, Ultra, and Team plans", and "Claude keeps working without stopping to ask about every step".
- [ ] In Manual, "Needs approval" asks for permission and "Blocked" is denied.

## 6. The job
- [ ] Paste the posting brief. Every post: saveToDraft set to true ("Save as a draft instead of scheduling it").
- [ ] Allow each create_post prompt after a quick look. Deny anything you didn't expect, such as edit_post.

## 7. Approve and schedule in Buffer
- [ ] Publish dashboard > the channel's name on the left > Drafts (in Calendar view, click List view first).
- [ ] Check each draft: facts, tone, nothing you can't promise. Pencil icon to edit.
- [ ] Pencil icon > Set Time > save > Schedule Post. Or Add to Queue for the next free slot.
- [ ] The catch: "Pre-scheduling your draft will not cause it to automatically publish at the date and time you selected unless that draft post is moved to the queue".
- [ ] Instagram: every post needs a picture or video; a personal Instagram profile gets a reminder to post it yourself.
- [ ] Check it worked: the Calendar shows every scheduled post on its day.
- [ ] Monday check, in Claude: "Show me all my scheduled Buffer posts for this week".

## 8. Each network's own rules (quoted 2026-11-30)
- [ ] LinkedIn User Agreement 8.2: don't "Use bots or other unauthorized automated methods to access the Services, add or download contacts, send or redirect messages, create, comment on, like, share, or re-share posts, or otherwise drive inauthentic engagement".
- [ ] Meta Terms 3.2: "You may not access or collect data from our Products using automated means (without our prior permission)".
- [ ] Instagram publishing through Meta's route: Instagram professional accounts; "limited to 100 API-published posts within a 24-hour moving period."

## Working alone? The n8n route (as the pages showed it on 2026-11-30)
- [ ] n8n Starter: "20€ /mo, billed annually", 2.5K workflow executions. https://n8n.io/pricing/
- [ ] n8n's Buffer node: "built and maintained by our partners at Buffer and verified by n8n"; create an idea, create a post. It needs a personal key: Buffer, profile icon (lower left) > Apps & Integrations > Integrations > n8n > + New Key.
- [ ] Approval step: "You can make an AI agent wait for human approval, in Slack, n8n Chat, or another channel, before it runs a specific tool." https://docs.n8n.io/advanced-ai/human-in-the-loop-tools/

Sources: anthropic.com/legal/consumer-terms ; claude.com/pricing ; support.claude.com/en/articles/9266767 ; support.claude.com/en/articles/13345190 ; support.claude.com/en/articles/11176164 ; claude.com/connectors/buffer ; developers.buffer.com/guides/integrations/claude.html ; developers.buffer.com/guides/integrations/mcp.html ; buffer.com/pricing ; support.buffer.com (Saving and scheduling draft posts; Managing and approving draft posts; Connecting Buffer to automation tools and AI assistants) ; linkedin.com/legal/user-agreement ; facebook.com/legal/terms ; developers.facebook.com/docs/instagram-platform/content-publishing ; n8n.io/integrations/buffer ; docs.n8n.io/advanced-ai/human-in-the-loop-tools ; n8n.io/pricing
```
