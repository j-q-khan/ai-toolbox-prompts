# Full code: AI Citation Checker: Catch Fake Citations With Zotero

This video's files, written from the makers' docs (checked 2026-12-12), not run. Every citation in them is made up on purpose, and every D.O.I. uses the prefix 10.0000, which doi.org reports as not found, so nothing can be added to a Zotero library from them.

### 1. ai-citation-check.txt
```
AI CITATION CHECK: FIVE CHECKS FOR EVERY REFERENCE AN AI TOOL GIVES YOU
Facts checked 2026-12-12 (Zotero 10.0.10), from the makers' own pages. Written for this video, not run.

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

WHY CHECK
- AI tools can make up sources that look real. Anthropic's docs: "Even the most advanced language models, such as Claude, can sometimes generate text that is factually incorrect or inconsistent with the given context."
- A failed check is a warning sign, not proof: a copying slip can fail a check too. Keep the reference out of your paper until you find the real source.

FOR EACH REFERENCE
[ ] 1. THE DOI AT DOI.ORG
      A DOI is a paper's permanent ID. It starts with "10." and has a slash in it.
      Copy it exactly, paste it into the box at https://www.doi.org/ and submit.
      A real DOI opens the paper's page. Check it is the same paper.
      "This DOI cannot be found in the DOI System." means a warning sign. First check you copied every character (doi.org lists "The DOI was copied incorrectly" as one possible reason).

[ ] 2. ADD ITEM BY IDENTIFIER IN ZOTERO
      In Zotero's toolbar, click the magic-wand button (Add Item by Identifier).
      Paste the DOI (or an ISBN, PubMed ID or arXiv ID) and press Enter (Return on a Mac).
      Compare the new item with the AI's version: title, authors, year, journal. All four must match.
      Nothing added, and a "Lookup Failed" message? The identifier didn't resolve: a warning sign.
      Added the wrong paper? Right-click only that one new item and choose "Move Item(s) to Trash...". Touch nothing else in your library.

[ ] 3. NO IDENTIFIER? SEARCH CROSSREF
      Search the exact title at https://search.crossref.org/
      Look for one result whose title, authors and year all match.
      None? Try the first author's surname plus a few unusual words from the title.
      Still none? Leave it out of your paper for now.

[ ] 4. RETRACTED?
      A retracted paper is one its journal has withdrawn.
      Zotero checks your items against Retraction Watch data. A retracted item is flagged in the items list, with a warning at the top of the item pane, and Zotero warns you before you cite it with its word processor plugin.
      This works only for items with a DOI or PMID (in the DOI field, or in Extra as "DOI:", "PMID:" or "PubMed ID:").

[ ] 5. OPEN THE PAPER AND FIND THE SENTENCE
      Search the paper for the exact sentence or claim the AI quoted.
      Not there? Don't cite this paper for that claim.

ASK THE AI FOR PROOF UP FRONT (add this to your prompt)
For every source you cite, give its DOI and one exact quote from it that supports the claim. If you can't find a real source with such a quote, say "I don't know" instead of guessing.

- Anthropic's docs suggest having Claude "cite quotes and sources for each of its claims", and: "If it can't find a quote, it must retract the claim."
- They also say: "although these techniques significantly reduce hallucinations, they don't eliminate them entirely." So still run the five checks.

MANY DOIS AT ONCE
- Paste several identifiers into the magic wand at once, separated by spaces, commas or line breaks. Then compare each new item.

Sources (checked 2026-12-12):
- https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
- https://www.doi.org/
- https://www.zotero.org/support/adding_items_to_zotero
- https://search.crossref.org/
- https://www.zotero.org/blog/retracted-item-notifications/
- https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/
- https://www.zotero.org/support/collections_and_tags
```

### 2. practice-citations.txt
```
MADE-UP PRACTICE CITATIONS: NOT REAL PAPERS
Invented for practising the five checks in ai-citation-check.txt. The authors, titles, journals and quotes are all made up.
Every DOI here starts with 10.0000, a prefix doi.org reports as not found (checked 2026-12-12), so doi.org finds nothing and Zotero's magic wand adds nothing to your library.

1. Example, T., & Placeholder, P. (2025). A made-up study of moon phases and spreadsheet errors. Journal of Imaginary Findings (not real), 12(3), 45-67. https://doi.org/10.0000/example
   Try: check 1 (doi.org) and check 2 (Add Item by Identifier).

2. Placeholder, R. (2024). Invented results on how houseplants grade essays. Practice Review of Pretend Studies (not real), 3(1), 1-9.
   No DOI given. Try: check 3 (search the title at search.crossref.org; no result should match its title, authors and year).

3. Example, T. (2023). A pretend survey of socks that vanish in the wash. Journal of Imaginary Findings (not real), 7(2), 101-110. https://doi.org/10.0000/example-3
   The made-up quote an AI might give with it: "Ninety percent of socks vanish on Tuesdays."
   Try: checks 1 and 2, then ask yourself where you would search for that sentence (check 5).

When you're done: nothing was added to Zotero, so there is nothing to remove. If anything did appear, right-click only that one item and choose "Move Item(s) to Trash...". Delete this file whenever you like.
```
