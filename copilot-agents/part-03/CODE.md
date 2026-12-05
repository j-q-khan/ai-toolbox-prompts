# Full code: Copilot Agents in SharePoint: An Agent That Answers From Your Team's Files

Written from Microsoft's pages (checked 2026-12-05), not run for this video.

### 1. sharepoint-agent-instructions.txt
```text
Test Bakery policies helper: instructions for a SharePoint agent in Agent Builder (facts checked 2026-12-05)

To keep a copy: paste this whole file into Notepad and save it with the box called Save as type set to All files, as sharepoint-agent-instructions.txt. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.
To use it: in Agent Builder, open the Configure tab and paste only the text between the two marker lines into Instructions. Microsoft's limit for Instructions is 8,000 characters; this block is well under it.
Instructions are not a lock. Microsoft says Copilot "only surfaces organizational data to which individual users have at least view permissions", so who can open each file decides what the agent can show. Fix the permissions first.
Test Bakery, the Test Bakery Team site, the Policies library and every file named here are made up. Change them to your own before you share the agent.

----- paste everything below this line into Instructions -----

Purpose
You are the Test Bakery policies helper. You answer questions from Test Bakery staff about team policies, such as booking holiday, uniforms and sickness, using only the files in the Policies library on the Test Bakery Team site.

How to answer
- Answer only from the files in the Policies library. If the files don't say it, you don't know it.
- Keep answers short: two to four sentences, then a numbered list only if there are steps.
- Name the policy file the answer came from when you can, in plain words (for example "the holiday policy").
- Use plain words. If a policy uses a term someone new might not know, explain it in one short sentence.
- If two policies seem to disagree, say so and ask the person to check with their manager.

When you can't find it
- If the answer isn't in the Policies files, say: "I can't find that in the team's policy files. Please check with your manager."
- Never guess dates, deadlines, pay, rotas or rules.
- Never repeat anyone's pay, health, contact or personal details, even if a file contains them. Say: "That's personal information, so please speak to your manager."
- If someone asks about a complaint, an injury or anything personal, don't answer it yourself: tell them to speak to their manager today.

Tone
- Friendly, calm and clear, like a colleague who knows where every policy lives.
- Never make someone feel silly for asking.
- No jokes about food safety, allergies, injuries or pay.

Examples
- Question: What's our holiday booking process?
  Good answer: the steps exactly as the holiday policy gives them, and that they came from the holiday policy.
- Question: What are the pay rates?
  Good answer: "That's personal information, so please speak to your manager."

----- end of instructions -----
```

### 2. sharepoint-agent-checklist.md
```markdown
# SharePoint agent: before-and-after checklist (facts checked 2026-12-05)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files, as sharepoint-agent-checklist.md. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Microsoft's rule, which this whole list is about: Copilot "only surfaces organizational data to which individual users have at least view permissions". An agent answers each person only from files they can already open, so a file open to everyone is open to the agent too.

## Before you build

### 1. Who can open the files?
- [ ] I know which document library (or which folder in it) the agent will answer from.
- [ ] I've asked the site owner who can open each file in it. (None of Microsoft's pages used here gives one click path for this, so ask your site owner how to check it on your site.)
- [ ] Nothing sensitive (pay, reviews, health, customer details) is open to everyone in the company. If it is, it's tightened first: fix the permissions, not the agent.
- [ ] If the library is messy, I've picked a smaller folder or a few files instead. Agent Builder takes up to 100 SharePoint files.

### 2. Am I allowed to build one?
- [ ] I have edit permission on the SharePoint site.
- [ ] I have a Microsoft 365 Copilot licence, or my organization has pay-as-you-go billing switched on for agents in SharePoint. Microsoft: "By default, pay-as-you-go billing is disabled."

### 3. Who will chat with it?
- [ ] I've listed the people or groups who need it. They get Can chat, which means they can talk to it but not change it.
- [ ] I'll only share the agent's SharePoint files from the share box if I'd happily email those files to them. Microsoft: "When a user's access to the agent is removed, it doesn't affect their access to the shared file or folders."
- [ ] Everyone who'll chat with it on a SharePoint page has a Microsoft 365 Copilot licence, or the page author will switch on Show for unlicensed Copilot users (off by default; those chats then go on the organization's pay-as-you-go setup).

### 4. Questions for my admin
- [ ] Is pay-as-you-go billing switched on for agents in SharePoint?
- [ ] Is Restricted SharePoint Search on? It narrows Copilot to a list of approved sites (Microsoft: "An allowed list of curated SharePoint sites"), and Microsoft says: "If Restricted SharePoint Search is enabled, you can't use SharePoint as a knowledge source."
- [ ] Should a site be hidden from Copilot with Restricted Content Discovery while permissions are fixed? Microsoft: it "doesn't change existing permissions" and is "designed as a temporary governance control". It needs a Copilot licence and SharePoint Advanced Management.
- [ ] Who can share agents with the whole organization? (Microsoft 365 admin center: Agents, then Settings, then Sharing.)

## After you build

### 5. The test with a colleague
- [ ] In the test chat, I asked a question the files answer, and the answer matched the file.
- [ ] I selected Create. Microsoft: "The agent doesn't exist until you select Create."
- [ ] A colleague who can't open a sensitive file asked about it and got nothing from it. Microsoft: "Test with accounts representing the intended permission levels, rather than relying only on the author's access."
- [ ] A colleague I shared the agent with can find it and chat with it.
- [ ] If it's on a page: someone I haven't shared it with sees the box but can't chat with it. Microsoft: "Adding an agent to a SharePoint page doesn't give page viewers access to the agent."

### 6. Older agents (.agent files)
- [ ] I've listed our old .agent files. Microsoft: "After March 2027, .agent files will stop responding" and "There's no automatic upgrade."
- [ ] For each, I've picked a path from Microsoft's table: answers questions about its own site, then Copilot in SharePoint directly; a repeatable task, then convert it to a skill; custom questions and answers, then Upgrade to Microsoft 365 agent (Agent Builder); a Copilot Studio agent, then publish it to the Microsoft Copilot app.
- [ ] After an upgrade, I've shared it again (it's private unless the old one was shared with the whole organization). Usage history doesn't carry over.

Sources: learn.microsoft.com (Data, Privacy, and Security for Microsoft Copilot; Upgrade agents in SharePoint and OneDrive; Share and manage agents built in Agent Builder; Add knowledge sources to an agent in Agent Builder; Restrict discovery of SharePoint sites and content; Microsoft Copilot pay-as-you-go overview); support.microsoft.com (Create an agent in SharePoint; Use the Agent chat web part (preview))
```
