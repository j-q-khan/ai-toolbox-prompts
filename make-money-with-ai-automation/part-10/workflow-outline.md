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
