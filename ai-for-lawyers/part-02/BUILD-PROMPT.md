# Claude build prompt: AI for Lawyers, Part 2 (facts checked 2026-12-12)

Paste this into Claude in a new chat. It writes a contract review checklist and a review table template, then fills the table in for an invented supplier NDA, all marked as a draft for a qualified lawyer to check. It uses only invented details and doesn't need any files.

Goal: write two short Markdown documents I can copy: a contract review checklist and a review table, filled in for an invented example, so I can reuse both on real agreements in a tool my firm has approved.
Inputs: none. Use only the invented example below. Never ask me for real client details.
Steps, in order:
1. Write contract-review-checklist.md: one question per line, grouped as Term and termination, Money and liability (including indemnity, explained in one plain sentence), Confidential information (what counts, how long it lasts, return or destruction at the end), Governing law and disputes, and Anything unusual. Put "Draft for a qualified lawyer to check. Not legal advice." at the top.
2. Write contract-review-table.md: first an empty template with the columns Clause, What it says, The risk, Question for the client, Checked in the original (an empty box). Then the same table filled in for this invented example: Sunrise Bakery (invented) receives a mutual non-disclosure agreement from Northfield Flour Supply (invented). It has three issues: the secrecy obligations never end, the indemnity is one-sided so only the bakery pays, and there is no clause about returning or destroying information at the end. Leave every "Checked in the original" box empty.
3. Under the filled table, add one line: "Every row must be checked against the original agreement by a qualified lawyer before anyone signs."
4. Show each document in its own code block so I can copy it, and say how to save it: in Notepad with Save as type set to All files, or on a Mac in TextEdit after choosing Format, then Make Plain Text.
Safety: invented names only; no real party, person or matter; nothing is legal advice.
Output: the two documents in code blocks, and a two-line note on how to use them.
