# Google Antigravity: build an app from one prompt, review checklist (facts checked 2026-11-28 on antigravity.google)

The App ships new versions several times a week. Before you rely on a line, open its source and check the date.

## 1. Before you send the prompt
- [ ] A new, empty folder (for example test-bakery-app), added as a project: New Project icon, Add Folder, Create
- [ ] The prompt starts with /plan, so the agent writes a plan and waits for your approval
- [ ] The prompt answers Google's four questions: the goal, the scope, the constraints, and how to check it's done
- [ ] When asked for a mode, pick Local mode
- [ ] The permissions picker in the message box says Default (or Request Review, if the terminal sandbox isn't available; on Windows the sandbox needs Windows 11 24H2 or later with the August 2026 update)

## 2. The plan
- [ ] If the agent asks you a question or two first, answer them; the plan comes after
- [ ] Open the Implementation Plan card and look for: the three cakes, the two files, no checkout or payment step
- [ ] Something off? Highlight the text or pick a plan step and add a comment (comments go with your next message)
- [ ] Click Proceed (no Proceed button? type proceed in the message box)
- [ ] If an updated plan comes back, check it again

## 3. While it builds
- [ ] If it asks to run a command outside the sandbox, look at the command first; not sure, don't approve it, and ask why
- [ ] If the browser subagent asks to allow actions on your own page, Yes, allow this time is enough
- [ ] Anything going wrong in the browser tab? The red Stop button at the bottom of the tab halts it

## 4. Check what it made
- [ ] The agent's report: 2 Lemon Cakes should come to $36.00
- [ ] Overview panel, Artifacts: open the Walkthrough (a summary of the changes; with /plan it's asked to include screenshots)
- [ ] Overview panel, Files: only index.html and style.css in the folder, nothing else
- [ ] Your folder doesn't use Git, so the Review row isn't the place to look for now

## 5. Fix one thing
- [ ] One follow-up prompt: what's wrong, what to change, "change nothing else", and the same browser check
- [ ] Heading the wrong way? Click Stop, then Revert on an earlier prompt, and send a clearer one

Sources: antigravity.google/docs/learn/prompting ; antigravity.google/docs/plan ; antigravity.google/docs/implementation-plan ; antigravity.google/docs/artifact-review ; antigravity.google/docs/walkthrough ; antigravity.google/docs/side-panel ; antigravity.google/docs/browser ; antigravity.google/docs/permissions ; antigravity.google/docs/sandbox
