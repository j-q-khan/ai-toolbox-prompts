# Claude build prompt: Zotero in Word and Google Docs: Add Citations and a Bibliography

Part 2 of the Zotero and AI Research series. Copy everything below the line into Claude Code.

What it builds: three made-up test items (practice-items.ris), a practice essay with [CITE HERE] markers (practice-essay.txt) and the "plugin not showing" fix checklist (word-plugin-not-showing.txt), in an empty folder, for you to import into a "Zotero test" collection and cite in a new, blank document.
What you need: Zotero installed, Word or Google Docs (with the Zotero Connector), and Claude Code (Anthropic's coding assistant) if you want it to write the files; otherwise copy the three files from this folder.
Safety: it writes three files in an empty folder and nothing else; it never opens your Zotero library or data folder, Word's add-ins or settings, or your documents; it installs and runs nothing.
Use this if you already use Claude Code, Anthropic's coding assistant; otherwise the checklist works on its own. Paste this into Claude Code, started in an empty test folder (for example zotero-cite-practice). It writes three plain files in that folder and nothing else: it never opens, changes or reads your Zotero library, Zotero's data folder, Word's settings or add-ins, or any Google account. You do the import and the citing yourself, in a collection named "Zotero test" and a new, blank practice document. Written from Zotero's docs, checked 2026-12-12. Nothing here was run for the video.

---

Goal: give me made-up test items and a practice text to try Zotero's Word or Google Docs citing on, plus my "plugin not showing" fix checklist, without touching my real library or my real documents.
Steps, in order:
1. Confirm the folder you're in is empty. If it isn't, list what's there and stop.
2. Write practice-items.ris: three made-up items in RIS format (two journal articles, one book). Every title starts "TEST ITEM, not a real source:", every author is "Example, Test", every journal or publisher name ends "(not real)", and add a note line "Made-up test item for practising in Zotero. Delete when done." Give them no DOI, ISBN, URL or any other identifier, so nothing can be mistaken for a real source.
3. Write practice-essay.txt: three short paragraphs of plain, made-up text about study habits, each ending with the marker [CITE HERE], and a last line "[BIBLIOGRAPHY HERE]". No real facts, names or sources.
4. Write word-plugin-not-showing.txt with the checklist text that follows this prompt, unchanged. If it isn't there, ask me for it; never write your own.
5. Show me the three files, then tell me how to use them myself:
   a. In Zotero, right-click My Library, choose "New Collection…" and name it "Zotero test"; select it; then File → "Import…" → "A file", and pick practice-items.ris. If the items land in a new collection named after the file instead, drag them into "Zotero test".
   b. Word: open a new blank document, paste in practice-essay.txt, click the Zotero tab, Document Preferences, pick a style; at each [CITE HERE] click Add/Edit Citation, type "Example" and press Enter twice; at [BIBLIOGRAPHY HERE] click Add/Edit Bibliography.
   c. Google Docs: make a new blank document, paste the text, and use the Zotero menu the same way. The first time, Google asks you to pick your account and allow Zotero to edit your documents; only do this in an account you're happy to use for the test.
6. Tell me how to remove it all afterwards: delete the practice document; in Zotero's "Zotero test" collection, select the three TEST ITEM entries, right-click and choose "Move Item(s) to Trash…" (pressing Delete inside a collection only takes them out of that collection), then open the Trash, select only those three and click "Delete Permanently…" (emptying the whole Trash would also delete anything else you've put there), and right-click "Zotero test" (and any collection named after the file) and choose "Delete Collection…".
Safety: write only those three files in this folder. Never open, read or change anything in Zotero's data folder, my real library, Word's Startup folder, Zotero.dotm, Word's Trust Center or macro settings, the Windows registry, or any document of mine. Don't install anything, don't run any network command, and don't commit anything.
Output: the three files, and the practice and clean-up steps.

The checklist text, word for word:

```text
ZOTERO TAB OR MENU NOT SHOWING: FIX CHECKLIST (facts checked 2026-12-12, Zotero 10.0.10)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

On a work or school computer, ask your IT team before changing Trust Center or macro settings. Zotero's docs say IT may block add-ins on purpose.

FIRST, CHECK THE BASICS
[ ] Zotero is installed and open. The Word and LibreOffice plugins come with Zotero and install themselves when Zotero first starts.
[ ] Your Word is supported: Windows, Word 2010-2024 or Office 365 (not Word 2010 Starter Edition). Mac, Word 2016-2024 or Office 365. LibreOffice 5.2 or later.
[ ] Google Docs: the Zotero Connector is installed in Chrome, Firefox, Edge or Safari, and the Zotero app is open. Connectors are desktop only, so not on a phone.

WORD, ANY COMPUTER: REINSTALL THE PLUGIN FROM ZOTERO
[ ] Quit Word.
[ ] Open Zotero's settings: Edit, then Settings (Windows) or Zotero, then Settings (Mac).
[ ] Click Cite, scroll down to Word Processors, click "Install Microsoft Word Add-in".
[ ] Start Word again. The Zotero tab should be along the top.
[ ] Still missing? Quit Word, restart Zotero, then start Word. Then try restarting the computer, starting Zotero before Word.

WORD FOR WINDOWS: STILL MISSING
[ ] Word: File, Options, Add-ins. Look for Zotero.dotm in the list.
[ ] Under "Inactive Application Add-ins": pick "Word Add-ins" in the Manage box at the bottom, click "Go...", tick Zotero.dotm.
[ ] Under "Disabled Application Add-ins": pick "Disabled Items" in the Manage box, click "Go...", select Zotero.dotm, click Enable.
[ ] File, Options, Trust Center, "Trust Center Settings...", Add-ins: "Require Application Add-ins to be signed by Trusted Publisher" and "Disable all Application Add-ins" should be unticked. Restart Word.
[ ] Still missing: Trust Center Settings, Macro Settings, "Disable all macros with notification". Restart Word, then click "Enable Content" if Word asks.
[ ] On an institutional computer, your IT team may block it (for example the Microsoft Intune policy "Disable UI extending from documents and templates"). Ask them.
[ ] "This command is not available because no document is open": the Word add-on may not work for documents in OneDrive. Move the document to another folder.

WORD FOR MAC: STILL MISSING
[ ] Use the latest stable version of Word.
[ ] Word: Tools, Templates and Add-ins. "Zotero.dotm" should be under Global Templates and Add-ins, and ticked.
[ ] Clipboard-history apps can interfere. Switch them off for a test.

GOOGLE DOCS: THE ZOTERO MENU IS BLANK OR MISSING
[ ] Restart Zotero and your browser.
[ ] Switch off all other browser extensions, reload Google Docs, try again. Google Docs Offline "has been reported as interfering".
[ ] Chrome or Edge: right-click the Save to Zotero button, "This Can Read and Change Site Data", choose "On All Sites".
[ ] Safari: Safari settings, Websites tab, Zotero Connector, set the sites and "For other websites" to Allow.
[ ] Still not working: try a new browser profile or another browser.
[ ] "The Google account you selected does not have permission to edit this document": you picked the wrong Google account.
[ ] Troubleshoot in a new, empty document or a copy (File, "Make a copy...").

CITING WELL
[ ] Pick the style first: Document Preferences (Word) or Zotero, Preferences (Google Docs). Over 10,000 more styles: Zotero settings, Cite, "Get additional styles...", or https://www.zotero.org/styles
[ ] Page numbers: in the citation search, type "p.34", "p34" or "34" before you press Enter.
[ ] Type "ibid" to pick the last cited work.
[ ] Don't type over a citation by hand: Zotero stops updating it.
[ ] Word: keep "Fields" in Document Preferences unless you work with LibreOffice users.
[ ] Unlink Citations is irreversible. Use it only on a final copy (Google Docs: File, "Make a copy...", then Zotero, "Unlink Citations" in the copy).
[ ] Zotero warns you before you cite a retracted item that has a DOI or PMID.
[ ] Don't open a Zotero Word document in Google Drive's own editor: Zotero's docs say that breaks its citations.

Sources: zotero.org/support/word_processor_integration ; zotero.org/support/word_processor_plugin_usage ; zotero.org/support/word_processor_plugin_troubleshooting ; zotero.org/support/google_docs ; zotero.org/support/system_requirements ; zotero.org/support/styles ; zotero.org/support/preferences ; zotero.org/download ; zotero.org/blog/retracted-item-notifications
```
