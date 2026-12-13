# Full code: AI for Lawyers: AI Agents and Automation for Law Firms

The two files for this video, written from the State Bar of California's guidance, the makers' own pages and the projects' READMEs (checked 2026-12-12). They were written from the docs, not run for this video.

### 1. law-firm-automation-map.md
```
# Law firm automation map: each step, the tool, who signs off, the data line (facts checked 2026-12-12)

To keep a copy: paste this into Notepad and save it as law-firm-automation-map.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

This is not legal advice. Check your firm's rules first, and put real client information only into a tool your firm has approved. Every example here is invented.

## Why every step has a sign-off
The State Bar of California's Practical Guidance (approved May 14, 2026): "The degree of attorney diligence and supervision must correspond to the level of system access and autonomy." It also says agentic AI can have "the capacity to conclude tasks without human review or approval. Yet, this autonomy does not satisfy a lawyer's duty to exercise independent judgment". https://www.calbar.ca.gov/Portals/0/documents/ethics/Generative-AI-Practical-Guidance.pdf

## The map
| Step | What a tool can do | Example tools (checked 2026-12-12) | Who signs off, and when | The data line |
|---|---|---|---|---|
| 1. Intake | Turn an enquiry form into a new matter; sort new enquiries | Lawmatics ("legal case intake software built for law firms"; Merlin add-ons "Available to add on for an additional fee"; price on request when checked). docassemble or Document Assembly Line for your own intake questionnaire | A lawyer checks the new matter, and runs the firm's own checks, before anyone replies. Automatic replies stay off until the firm has approved their wording | Confidential from the first message. Approved tools only |
| 2. Deadlines | Work out the last day to file, serve or pay, with each step and its rule | lexdays (open source, AGPL-3.0; built mostly for courts in Türkiye, England and Wales, Germany and the EU Court of Justice; its only US pack counts days under FRCP 6, with no state court rules). Your calendar, with reminders | A person checks every date against the court's own rules before relying on it. lexdays: "an informational tool, not legal advice" | Dates and case names stay in approved tools |
| 3. First-draft documents | Ask questions one screen at a time and fill in a document, such as an engagement letter | docassemble (MIT), Document Assembly Line (MIT), Assembly Line Weaver (MIT) | A lawyer checks every draft before it goes to the client or a court | Self-hosted tools hold client data only after the firm approves and secures them |
| 4. Filing paper | Scan paper into a searchable archive | Paperless-ngx (GPL-3.0) | Someone checks what was filed where | Same as above: approved and secured first |
| 5. Hand-offs between steps | Move a request from one step to the next | n8n (an automation app; fair-code, not open source). One developer's n8n legal ops templates (MIT), a demo with invented data | A step that needs approval must wait for a recorded decision. The templates' own README: "Putting a request in a review queue doesn't mean the workflow waits for approval." | Never connect a demo to real accounts |

## Links (checked 2026-12-12)
- Lawmatics: https://www.lawmatics.com/ and https://www.lawmatics.com/pricing
- docassemble: https://docassemble.org/ and https://github.com/jhpyle/docassemble
- Document Assembly Line: https://github.com/SuffolkLITLab/docassemble-AssemblyLine
- Assembly Line Weaver: https://github.com/SuffolkLITLab/docassemble-ALWeaver ("Upload a labeled PDF or DOCX file, and the Assembly Line Weaver will produce a runnable, clean code, draft of a Docassemble interview that you can continue to edit and refine.")
- lexdays: https://github.com/DoGood-Studio/legal-deadline-calculator
- Paperless-ngx: https://github.com/paperless-ngx/paperless-ngx
- n8n legal ops templates: https://github.com/lorenzespinosa/n8n-legal-ops-templates ("This is not legal advice or a production integration.")
```

### 2. agent-safety-checklist.md
```
# Agent safety checklist for a law firm (facts checked 2026-12-12)

To keep a copy: paste this into Notepad and save it as agent-safety-checklist.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

This is not legal advice. Check your firm's rules first.

An agent is an assistant that takes steps, not only answers: it can fill in a form, save a file or send an email. So before it touches real work:

## Before you switch it on
- [ ] The firm has approved this tool for client information, in writing.
- [ ] You know everything it can reach: which folders, inboxes, calendars and systems.
- [ ] You know everything it can do by itself: send, file, delete, book, bill.
- [ ] You tried it with invented data first, never a real client's matter.

## Every step that matters has a person
- [ ] Nothing goes to a client or a court until a person has checked it and approved it.
- [ ] A step that needs approval really waits for a recorded decision. A review queue on its own doesn't make a workflow wait.
- [ ] Automatic replies to new enquiries stay off until the firm has approved their wording.
- [ ] Every deadline is checked against the court's own rules by a person.
- [ ] Every citation and quote in a draft is checked against the source (see Part 1's routine).

## Confidential from the first message
- [ ] An enquiry is treated as confidential even before the person signs.
- [ ] State Bar of California: "an attorney must not input any confidential information of the client into a generative AI solution that may present material risks to confidentiality or security, absent informed client consent"

## Supervision matches what it can do
- [ ] State Bar of California, Practical Guidance (approved May 14, 2026): "The degree of attorney diligence and supervision must correspond to the level of system access and autonomy."
- [ ] The more it can reach and do alone, the more often a person checks its work.

## Why: a court order
- Mata v. Avianca, Inc., No. 22-cv-1461 (PKC), a federal court in New York (S.D.N.Y.), opinion and order on sanctions, June 22, 2023: "A penalty of $5,000 is jointly and severally imposed on Respondents", over "non-existent judicial opinions with fake quotes and citations created by the artificial intelligence tool ChatGPT". https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_1.pdf

Sources: https://www.calbar.ca.gov/Portals/0/documents/ethics/Generative-AI-Practical-Guidance.pdf
```
