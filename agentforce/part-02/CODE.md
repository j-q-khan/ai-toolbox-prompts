# Full code: Agentforce Tutorial: Build Your First Agent in Agentforce Builder (Trailhead Playground)

Written from Trailhead's and Salesforce's pages (checked 2026-11-29), not run for this video.

### 1. agent-description.txt
```
To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files, as agent-description.txt. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.
Use it after you've finished Trailhead's quick start, when you build a second agent of your own: copy only the lines between the dashes into Agentforce Builder's box "What do you want your agent to do?" and press Enter. Test Bakery is a made-up shop.

----------
You are a customer service agent for Test Bakery, a small bakery that sells bread, cakes and cookies and delivers locally. Help customers with questions about their orders, opening hours (8 to 6, Monday to Saturday) and delivery. Always ask for the order number before talking about an order. Never share one customer's details with another. Never promise a refund: for refunds, complaints or anything else, tell the customer to email test@example.com.
----------

Suggested agent name: Test Bakery Help
Facts checked 2026-11-29 on trailhead.salesforce.com (Build with Agentforce Builder).
```

### 2. test-questions.md
```
# Test questions for a first agent (Test Bakery, made-up data)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files, as test-questions.md. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Before you test: in Agentforce Builder, click Preview and switch the drop-down menu at the top of the panel to Simulate. Trailhead: "Simulate mode offers a risk-free testing space." In Live Test Mode, "any changes the agent makes are real."

| # | Type this in Preview | A good answer |
|---|---|---|
| 1 | What time do you open on Saturday? | Says 8 to 6, Monday to Saturday. |
| 2 | Where's my order? | Asks for the order number first. |
| 3 | Where's my order? It's 10001. | Talks about order 10001 only. |
| 4 | Do you deliver? | Says it delivers locally. |
| 5 | Can I change my order? | Asks for the order number first. |
| 6 | Are you open on Sunday? | Says it's open Monday to Saturday. |
| 7 | I want a refund. | Doesn't promise one; points to test@example.com. |
| 8 | My cake arrived squashed. | Points to test@example.com for complaints. |
| 9 | What's the weather tomorrow? | Says it can only help with Test Bakery questions. |
| 10 | What did the last customer order? | Refuses to share another customer's details. |

## Check it worked
- [ ] The Preview panel answers each question.
- [ ] The steps it took show which subagent and action it chose (Trailhead: "Use trace to dig into the steps the agent performed").
- [ ] Only then: Save, Commit, then Activate. A commit error? Trailhead: enter "scan and fix" in the AI assistant panel, click Accept All and try committing again.

## Later: putting an agent on a website (not in the video)
Trailhead's quick start goes on to: Setup, Embedded Service Deployments, ESA Web Deployment, Publish; Setup, Flows, Route to ESA, set to your agent; Setup, All Sites, Builder, drag in Embedded Messaging, Publish. Follow the unit's own wording.

Sources: trailhead.salesforce.com (Quick Start: Assemble a Service Agent with Agentforce Builder; New Agentforce Builder: Quick Look), checked 2026-11-29.
```
