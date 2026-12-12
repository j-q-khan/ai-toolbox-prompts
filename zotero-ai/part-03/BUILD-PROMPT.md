# Claude build prompt: Zotero and Obsidian: Turn PDF Highlights Into Linked Notes

Part 3 of the Zotero and AI Research series. Copy everything below the line into Claude Code.

What it builds: a made-up practice item (practice-item.ris), a made-up practice paper (practice-paper.txt, which you turn into a PDF) and our ZotLit literature-note lines, in an empty folder.
What you need: Zotero 9 or 10, Obsidian 1.15.1 or newer (installer 1.13.4 or newer), and Claude Code (Anthropic's coding assistant) if you want it to write the files; otherwise copy them from CODE.md.
Safety: it writes three files in an empty folder and nothing else; it never opens your Zotero library, Zotero's data folder or any Obsidian vault; it installs and runs nothing.
Use this if you already use Claude Code, Anthropic's coding assistant; otherwise the template works on its own. Paste this into Claude Code, started in an empty test folder (for example zotlit-practice). It writes three plain files in that folder and nothing else: it never opens, changes or reads your Zotero library, Zotero's data folder or any Obsidian vault. You do the import, the highlighting and the template paste yourself, in a "Zotero test" collection and a new, empty vault. Written from Zotero's and ZotLit's docs, checked 2026-12-12. Nothing here was run for the video.

---

Goal: make a made-up practice paper and my ZotLit literature-note template, so I can try Zotero highlights → ZotLit notes without touching my real library or my real vault.
Steps, in order:
1. Confirm the folder you're in is empty. If it isn't, list what's there and stop.
2. Write practice-item.ris with exactly the text between the two lines of dashes below, unchanged (it's one made-up item with no DOI, ISBN, URL or other identifier):
----------
TY  - JOUR
TI  - TEST ITEM, not a real source: Practice paper about taking notes
AU  - Example, Test
PY  - 2026
JO  - Example Journal (not real)
N1  - Made-up test item for practising with ZotLit. Delete when done.
ER  - 
----------
3. Write practice-paper.txt with exactly the text between the two lines of dashes below, unchanged:
----------
TEST ITEM, not a real source: Practice paper about taking notes
TEST ITEM. Made-up text, not a real source.

This practice paper exists only so you can try highlighting in Zotero. Notes that point back to their source are easier to trust later. Highlight that sentence if you like.

A second paragraph gives you something else to mark. Writing your own words next to a quote helps you remember why you kept it. Try a different colour here.

The last paragraph is here so the page has a bit more text. When you're done practising, move this item to the Trash in Zotero and delete the test vault.
----------
4. Write literature-note-template.md with exactly the text between the two lines of dashes below, unchanged. Never write your own template.
----------
Citation key: {{ zt.citationKey }}
Authors: {{ zt.authorsShort }}
Published in: {{ zt.publicationTitle }}
DOI: {{ zt.DOI }}

## My thoughts


## Quotes I'll use
Drag highlights here from the sidebar.
----------
5. Show me all three files, then tell me what to do myself, in this order:
   a. Turn practice-paper.txt into a PDF: on Windows, open it in Notepad, choose Print and the printer "Microsoft Print to PDF"; on a Mac, open it in TextEdit and choose File, then "Export as PDF…". Save it as practice-paper.pdf.
   b. In Zotero, right-click My Library, choose "New Collection…" and name it "Zotero test"; select it; then File → "Import…" → "A file", and pick practice-item.ris. If the item lands in a new collection named after the file instead, drag it into "Zotero test".
   c. Drag practice-paper.pdf onto the TEST ITEM entry so it becomes its attachment. Double-click it, select two sentences and click a colour in the pop-up for each.
   d. If Better BibTeX is installed, check the TEST ITEM has a citation key. If it isn't, the note will be named by the title instead; that's fine for practice.
   e. In Obsidian, create a new, empty vault named zotlit-test. In it, open Settings → Community plugins, turn off Restricted mode, Browse, search "ZotLit", Install, then Enable.
   f. In the ZotLit "Zotero library" tab, find the TEST ITEM, choose Open PDF, then Write literature note. Make notes only for the TEST ITEM.
   g. To try the template, in the zotlit-test vault: Settings → ZotLit → Literature note profiles → the pencil on Default → the Note tab. Paste the text of literature-note-template.md on a new line below the line of links ("[Zotero](…)") and above "## Annotations", and change nothing else. Click Choose item and pick the TEST ITEM to see the preview.
   h. If Zotero ever asks to allow another application to make changes, click Deny; this practice doesn't need it.
6. Tell me how to remove everything afterwards:
   a. In Zotero, in the "Zotero test" collection, select the TEST ITEM, right-click and choose "Move Item(s) to Trash…" (pressing Delete inside a collection only takes it out of that collection), then open the Trash, select only the TEST ITEM (and its PDF, if it shows on its own), right-click and choose "Delete Permanently…" (never empty the whole Trash; it may hold your own items), and right-click "Zotero test" (and any collection named after the file) and choose "Delete Collection…".
   b. In Obsidian, turn ZotLit off in Settings → Community plugins, then delete the zotlit-test vault folder from your computer.
   c. If you changed the Default profile in your real vault, use Settings → ZotLit → "Restore built-in" there to go back.
Safety: write only those three files in this folder. Never open, read or change anything in Zotero's data folder, my real library or any Obsidian vault. Don't install anything, don't run any network command, and don't commit anything.
Output: the three files, and the steps above.
