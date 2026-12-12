# Contract review checklist, written before any AI sees the agreement (facts checked 2026-12-12)

To keep a copy: paste this into Notepad and save it as contract-review-checklist.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

Draft for a qualified lawyer to check. This is not legal advice. Check your firm's rules first, and put a real client's agreement only into a tool your firm has approved.

Why write it first: an AI assistant only checks what you ask about. A clean "no issues found" can hide a clause nobody asked it to look at.

## Term and termination
- [ ] How long does the agreement last, and how does it end?
- [ ] How long do the secrecy duties last after it ends? Do they ever end?
- [ ] Can either side end it early, and on what notice?

## Money and liability
- [ ] Indemnity (who pays if something goes wrong): is it mutual or one-sided?
- [ ] Is liability capped? Is anything left uncapped?
- [ ] Any penalty or fixed damages?

## Confidential information
- [ ] What counts as confidential? Are the usual exclusions there (already public, already known, independently developed, required by law)?
- [ ] Who may see it inside each business?
- [ ] At the end, must information be returned or destroyed, and confirmed in writing?

## Governing law and disputes
- [ ] Which law governs, and where are disputes heard?

## Anything unusual
- [ ] Non-solicitation, non-compete, exclusivity or assignment terms hiding in a "standard" agreement?
- [ ] Anything that differs from our own standard positions (our playbook)?

## After the AI review
- [ ] Every flag found and checked in the original wording.
- [ ] Every checklist item the AI marked "missing" confirmed missing in the original.
- [ ] A qualified lawyer signed off before anyone signs.

## Where the review can run (checked 2026-12-12)
- Microsoft Copilot in Word: "To open Copilot, select the Copilot button in the corner of your document." It may not appear if your subscription or organization's settings don't include it. Microsoft: "Prompts and responses are not used to train the underlying large language models." https://support.microsoft.com/en-us/office/chat-with-copilot-about-your-word-document-4482c688-a495-4571-bfcd-4a9fc6608090
- Spellbook (Word add-in): "Third-party paper redlined against your playbook, right in Word". Price on request when checked. https://spellbook.com/
- CoCounsel Legal (Thomson Reuters): works in Microsoft Word, Outlook and Teams. Price on request when checked. https://legal.thomsonreuters.com/en/products/cocounsel-legal

## Free tools (checked 2026-12-12)
- Legal plugin for Claude (Anthropic, Apache 2.0): "/review-contract: Review a contract against your organization's negotiation playbook." Save this checklist as its playbook file, legal.local.md (in Claude Code, in your project's .claude folder), so reviews start from your positions, not its built-in defaults. It "does not provide legal advice." https://github.com/anthropics/knowledge-work-plugins/tree/main/legal
- Contract Review skill (community, one developer, MIT): "AI-powered contract review with CUAD risk detection, market benchmarks, and lawyer-ready redlines." Its README lists "Not legal advice" first. https://github.com/evolsb/claude-legal-skill
- AI WorkDeck community edition (community, AGPL 3.0): "AI writes native tracked changes." https://github.com/AI-WorkDeck/aiworkdeck
- OpenContracts (MIT, self-hosted with Docker Compose): https://github.com/Open-Source-Legal/OpenContracts
- Accord Project templates (Apache 2.0): https://github.com/accordproject/template-archive
Try any of these with invented documents first, never a client's.

## Why every flag is checked: one court order
Mata v. Avianca, Inc., No. 22-cv-1461 (PKC), a federal court in New York (S.D.N.Y.), opinion and order on sanctions, June 22, 2023: sanctions for "non-existent judicial opinions with fake quotes and citations created by the artificial intelligence tool ChatGPT". "A penalty of $5,000 is jointly and severally imposed on Respondents". https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_1.pdf
