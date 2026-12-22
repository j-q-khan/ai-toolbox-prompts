# Full code: How to Make Money with AI Automation: Real Estate Agents and Missed Follow-Ups (Part 10)



### sample-follow-ups.md
```
# Sample follow-up list for the morning-drafts demo (2026-12-20)

From "How to Make Money with AI Automation: Real Estate Agents and Missed Follow-Ups (Part 10)" (How to Make Money with AI, Automate a Business).
Everything here is made up: the agent (Jordan), the business (Cedar Lane Homes), the people, the notes, the phone numbers (555-0100 to 555-0199 are set aside for examples), the places and the dates. Save the block below as follow-ups.csv in one test folder. A real agent's contacts are their business: they stay on the agent's own computer or accounts, never in your tools.

## follow-ups.csv (one line per person the agent promised to get back to; agreed says which channel they agreed to)

person_id,first_name,phone,note,due,channel,agreed,status
C01,Maya,555-0121,"2-bed near Cedar Park, after Friday",2027-03-09,email,yes,open
C02,Leo,555-0134,"might sell in spring, wants a rough valuation",2027-03-09,text,yes,open
C03,Priya,555-0146,"saw the open house on Birch Lane, wants similar",2027-03-11,email,yes,open
C04,Tom,555-0152,"said stop on 2027-03-02",2027-03-09,text,no,stopped
C05,Ana,555-0168,"first-time buyer, asked how offers work",2027-03-08,email,yes,open

## What the demo should give on the morning of Tuesday 2027-03-09

- Maya: draft (due today, open).
- Leo: draft (due today, open).
- Ana: draft (due yesterday, still open, so one day overdue).
- Priya: no draft yet (due Thursday 2027-03-11).
- Tom: never a draft (he said stop; status stopped).
- Nothing is sent: each draft shows on screen and goes on its task as a comment.
```

### draft-wording.md
```
# Draft wording (template, 2026-12-20)

From "How to Make Money with AI Automation: Real Estate Agents and Missed Follow-Ups (Part 10)".
Drafted with Claude from made-up names only, for the agent to approve word for word before any real use. The parts in double curly brackets come from the task. Each draft uses only the first name, the agent's first name and business, and the person's own note. It never describes the people who live in an area or says who a home or area suits (the Fair Housing Act, 42 U.S.C. 3604(c)), and never invents a listing, a price or a fact that isn't in the note. This isn't legal advice.

## The instruction the AI step gets (system prompt)

You draft one short follow-up for a real estate agent to check and send. Use only the first name, the agent's first name and business, and the note. Write two to four friendly sentences that remind the person what they asked about and offer one next step. Never describe the people who live in an area, never say who a home or area would suit, and never mention race, color, religion, sex, disability, family status or national origin. Never invent a listing, a price, a date or a fact that isn't in the note. Don't promise anything.

## 1. Follow-up e-mail (promotional: add the last two lines)

Subject: Following up on {{note_short}}

Hi {{first_name}}, it's {{agent_first_name}} from {{business}}. You mentioned {{note}}. Is this week still a good time to talk, or would next week suit you better?

To stop these e-mails, reply "stop" and I won't follow up again.
{{business}}, {{agent_postal_address}}

## 2. Follow-up text (only to people who agreed to texts)

Hi {{first_name}}, it's {{agent_first_name}} at {{business}}. Following up on {{note_short}}: is this week still good for a quick call? Reply STOP to opt out.

## 3. Opt-out confirmation (sent once, after STOP or any plain request to stop; nothing after it)

{{business}}: you won't get any more follow-ups from us. Thanks, {{agent_first_name}}.

## Example, made up

Hi Maya, it's Jordan from Cedar Lane Homes. You mentioned you're after a 2-bed near Cedar Park once Friday's past. Is this week still a good time to talk, or would next week suit you better?

## Before and after (the wording the agent fixes)

- Before: "a great street for young families" (shows a preference based on familial status).
- After: "2 bedrooms, a 5-minute walk to Cedar Park" (the home, not who should live there).
```

### workflow-outline.md
```
# Workflow outline: the morning follow-up drafts (2026-12-20)

From "How to Make Money with AI Automation: Real Estate Agents and Missed Follow-Ups (Part 10)".
Two parts: A is the real build, on the agent's own computer or accounts; B is the demo you show the agent, in your own test folder on made-up people. This isn't legal advice; the agent and their lawyer decide.

## A. The real build (the agent's own computer or accounts)

1. **Where it runs.** Vikunja (free version, AGPL-3.0; no Pro licence key) and Activepieces (MIT core only; nothing from packages/ee) run on the agent's own computer or a server the agent owns, under the agent's accounts. You get an account the agent creates, and the agent removes it when you stop. The contacts never move to your tools.
2. **The list.** In Vikunja, one list (Vikunja calls it a project) named Follow-ups. One task per person: "Follow up: first name", a due date and a short note on what they asked for. No surname, phone number, e-mail or street address in the note. Set a Default due time (Settings → General → Projects & Tasks), for example 8:00.
3. **The access key.** The agent makes an API token in Vikunja (Settings → API Tokens) for the Follow-ups list only, and pastes it into Activepieces themselves. You never keep it.
4. **The trigger.** Activepieces, Schedule piece, Every Day, at 9:00.
5. **Find what's due.** HTTP piece: ask Vikunja's API for the Follow-ups tasks with a filter for tasks not done and due before now (the syntax is in Vikunja's filter docs).
6. **The AI step.** For each task, the Claude piece's "Ask Claude" with Claude Haiku 5.5, on the agent's own paid Anthropic account, with the agent's written OK. Send only the first name and the note, with the system prompt in draft-wording.md.
7. **The output.** HTTP piece: add the draft to the task as a comment (Vikunja API, create a task comment).
8. **The human check.** Nothing sends itself. The agent opens Follow-ups, checks every word, fixes anything that sounds off, sends it from their own e-mail or phone, then marks the task done or moves the date.
9. **Fair housing.** No draft describes the people in an area or says who a home suits; the agent fixes any that does.
10. **E-mail rules (CAN-SPAM).** A promotional e-mail gives a clear way to opt out and the agent's postal address; every opt-out is honoured within 10 business days, and that person's task is marked stopped.
11. **Texting rules.** Texts only to people who agreed to texts; every text says "Reply STOP to opt out"; every STOP is honoured at once with one confirmation and nothing after it. If a tool ever sends the texts instead of the agent's own phone, its number is registered for A2P 10DLC first. The FCC's opt-out rules changed on November 25, 2026: the agent's lawyer looks over the plan.
12. **Off switch.** Turn the flow off in Activepieces; write where in the hand-over document.

Monthly (the retainer): wording updates, a check that every stop is honoured, fixes when their software changes.

## B. The demo (your own test folder, made-up people only)

1. **Vikunja.** Docker, port on 127.0.0.1 only. A Follow-ups list with the five tasks from sample-follow-ups.md (due dates and notes as shown; Tom's task marked done, with "stopped" in its note).
2. **Activepieces.** The Hobbyist Installation (one Docker container), port on 127.0.0.1 only, no tunnel. The first account you create becomes the admin. Put both containers on one Docker network, so Activepieces reaches Vikunja by its container name (inside a container, 127.0.0.1 is that container itself).
3. **The flow.** Schedule (Every Day) or a manual test run → HTTP: tasks due and not done → for each, Ask Claude with the system prompt and made-up names only (your own test API key, or skip the AI step and use the example drafts from draft-wording.md) → HTTP: add the draft as a comment.
4. **Show, never send.** No e-mail, texting or calling step anywhere. Each draft shows on screen and on its task.
5. **Clean up.** Stop and remove the containers and volumes, and delete the test folder.
```

### safety-checklist.md
```
# Safety checklist: before you touch any real contact (2026-12-20)

From "How to Make Money with AI Automation: Real Estate Agents and Missed Follow-Ups (Part 10)".
For you, the outside helper. This isn't legal advice; the agent and their lawyer decide.

- [ ] I build and test with made-up people only (sample-follow-ups.md).
- [ ] The real list lives only on the agent's own computer or accounts; their contacts never move to my tools, and I keep no copy.
- [ ] I work through an account the agent creates, with only the access the job needs, and the agent removes it when we stop.
- [ ] The Vikunja access key is made and kept by the agent.
- [ ] Only a first name and a short note go to the AI step, on the agent's own paid account, with their written OK. No surname, phone number, e-mail or street address.
- [ ] Nothing sends itself: the agent checks every word and sends each message.
- [ ] Fair Housing Act (42 U.S.C. 3604(c)): no draft describes the people in an area or says who a home suits; the agent fixes any that does.
- [ ] CAN-SPAM (15 U.S.C. 7704): a promotional e-mail has a clear way to opt out and the agent's postal address; opt-outs are honoured within 10 business days.
- [ ] Texts only to people who agreed to them; "Reply STOP to opt out" in each; every STOP honoured at once, with one confirmation and nothing after it.
- [ ] If a tool ever sends the texts, its number is registered for A2P 10DLC before the first one.
- [ ] No bought, rented or copied contact lists, ever.
- [ ] Vikunja's free version only (no Pro licence key); Activepieces' MIT core only (nothing from packages/ee).
```
