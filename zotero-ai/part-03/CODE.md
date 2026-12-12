# Full code: Zotero and Obsidian: Turn PDF Highlights Into Linked Notes

This video's files, written from ZotLit's and Zotero's docs (checked 2026-12-12), not run. The practice item and paper are made up on purpose and carry no identifiers. File 1, the template: our lines for ZotLit's Default profile: Settings → ZotLit → Literature note profiles → the pencil on Default → the Note tab. Paste them on a new line below the line of links ("[Zotero](…)") and above "## Annotations", and change nothing else, so ZotLit's own title, links and Annotations section stay. It uses ZotLit 2.2's Liquid fields (`zt.citationKey`, `zt.authorsShort`, `zt.publicationTitle`, `zt.DOI`). Check it with Choose item before you make notes. Undo: Settings → ZotLit → "Restore built-in". These lines are filled once, when a note is made: ZotLit: Update literature note refreshes only the properties at the top and leaves the body, these lines included, as written.

### 1. literature-note-template.md
```
Citation key: {{ zt.citationKey }}
Authors: {{ zt.authorsShort }}
Published in: {{ zt.publicationTitle }}
DOI: {{ zt.DOI }}

## My thoughts


## Quotes I'll use
Drag highlights here from the sidebar.
```

### 2. practice-item.ris
```
TY  - JOUR
TI  - TEST ITEM, not a real source: Practice paper about taking notes
AU  - Example, Test
PY  - 2026
JO  - Example Journal (not real)
N1  - Made-up test item for practising with ZotLit. Delete when done.
ER  - 
```

### 3. practice-paper.txt
```
TEST ITEM, not a real source: Practice paper about taking notes
TEST ITEM. Made-up text, not a real source.

This practice paper exists only so you can try highlighting in Zotero. Notes that point back to their source are easier to trust later. Highlight that sentence if you like.

A second paragraph gives you something else to mark. Writing your own words next to a quote helps you remember why you kept it. Try a different colour here.

The last paragraph is here so the page has a bit more text. When you're done practising, move this item to the Trash in Zotero and delete the test vault.
```
