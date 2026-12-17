# Full code: Gemini Notebook Slides (NotebookLM): Make a Deck and Export It to PowerPoint



### slide-deck-prompts.md
```
# Gemini Notebook slide decks: deck descriptions and the PowerPoint check list (checked 2026-12-17)
# Save it: copy this text from the link in the description.
# Windows: paste into Notepad, Save as, set the box called Save as type to All files, name it slide-deck-prompts.md
# Mac: paste into TextEdit, choose Format, Make Plain Text, then save it as slide-deck-prompts.md
# Every step comes from Google's help page "Generate Slide Decks in Gemini Notebook", read on 2026-12-17:
#   https://support.google.com/gemininotebook/answer/16757456
# Features and limits change. If a line here doesn't match the page, the page wins.

## Before you start
- You need a Google Account and to be signed in. Google's "Learn about Gemini Notebook" page: "Make sure you verify your age in your Google Account before accessing Gemini Notebook." https://support.google.com/gemininotebook/answer/16164461
- Slide decks: "At this time, this feature is only available to over 18 users." (checked 2026-12-17)
- "Slide decks are AI-generated and may contain visual or factual inaccuracies." Check every slide against your sources.
- You need edit access to the notebook to make or delete a slide deck.
- In the Studio panel, select Slide Deck, then choose "a format, output language, length, and sources", then describe the deck.

## Deck descriptions to paste (edit the parts in capitals)
Google's own example: "Create a deck for beginners using a bold and playful style with a focus on step-by-step instructions."

1. A class revision deck:
   Create a 10-slide revision deck on TOPIC for students, one idea per slide, plain language, with a short quiz question on the last slide. Use only my sources.
2. A lesson for a class (teachers):
   Create a lesson deck on TOPIC for AGE-GROUP students: a hook question, three key ideas with one example each, and a short task to finish. Keep text short; I will talk over it.
3. A work meeting update:
   Create a short update deck for a team meeting on PROJECT: where things stand, what's done, what's blocked, and the decisions we need. Clean, plain style, no jokes.
4. A summary of one report:
   Create a deck that summarises REPORT-NAME for people who haven't read it: the main finding, three supporting points with the page they come from, and what it means for us.
5. A how-to for beginners:
   Create a step-by-step deck for beginners on TASK, one step per slide, with what you'll see when each step worked.
6. A talk or pitch:
   Create a 6-slide talk on TOPIC for AUDIENCE: a problem, why it matters, the idea, one example, the next step. Large headings, very little text.

## Get the outline first (Google's steps)
- In the Slide Deck options, turn on Review outline notes, then select Generate now.
- "If you select Generate later, you'll schedule a generation of the slide deck without an outline."
- When the outline is ready, select Review in the Studio panel. "To refine your outline, add all of your feedback at once." Then select Proceed.
- "Once you select Proceed ... You will not be able to further refine your outline."

## Revise without wasting tries
- Select your deck in the Studio panel, then Revise at the top. On each slide, type what to change (text, layout or visuals). Your notes collect under "Pending Changes".
- Delete a slide: hover over it, More, Delete slide. Move a slide: drag its thumbnail.
- Then select Generate revised deck.
- "Every time you generate a revision, Gemini Notebook creates an entirely new slide deck." "there are quota limits to the total number of slide decks you can revise." So put all your changes into one revision.
- "At this time, sources are not taken into account during revisions." Check any fact you change yourself.
- Our suggestion (not Google's): download the version you like before you revise it.
- Limits: Google's usage page says the quota "refreshes every 5 hours until you reach your weekly limit". https://support.google.com/gemininotebook/answer/17670842

## Download
- Three dots menu next to the deck: "Download PDF Document (.pdf)" or "Download PowerPoint (.pptx)" (the page's "Download & share" section; its "Manage your Slide Deck" section names only the PDF download, checked 2026-12-17).
- To show it from the notebook: Start slideshow. Arrow keys move between slides; Esc leaves.

## The PowerPoint check list (ours, not Google's)
Google's page doesn't say whether the text in the PowerPoint file stays editable. Check before a talk depends on it:
- [ ] Open the .pptx in PowerPoint (or ONLYOFFICE Desktop Editors, free and open-source).
- [ ] If a yellow bar says Protected View, select Enable Editing first. Microsoft: files from the internet open "as read only or in Protected View", where "most editing functions are disabled", so you can't type in anything until you do. https://support.microsoft.com/en-us/office/what-is-protected-view-d6f09ac7-e6b9-4495-8e43-2bbcdbcb6653
- [ ] Click into a heading (if the first click puts a box round a group, click the words again). If you can type in it: real text. If you can't: the words are probably part of a picture (it may select as one picture, or nothing may select if it's the slide's background).
- [ ] Check at least three slides: the first, one in the middle, the last.
- [ ] Microsoft's Selection pane lists every item on a slide: on the Home tab, Select, then Selection Pane, or Alt+F10 (Microsoft's page; steps differ by version). https://support.microsoft.com/en-us/powerpoint/use-the-selection-pane-to-manage-objects-in-documents
- [ ] Look at the fonts: if your computer lacks one, PowerPoint may show a different font.
- [ ] Check every number, name and date against your sources.
- [ ] If slides are pictures, you can still show them, but you'll retype any words you need to change.
- [ ] Want it checked for you? The build prompt in this folder makes a small script that reports text or pictures, slide by slide.
```
