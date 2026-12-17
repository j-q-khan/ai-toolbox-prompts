# Build prompt: a PowerPoint text-or-picture checker (Gemini Notebook, Part 3 of 3)

Copy everything below into Claude Code.

Use this in Claude Code. It reads Google's public page and writes one small Python file, check_pptx.py; it signs in to nothing and changes nothing else.

Goal: build me a small checker that tells me, slide by slide, whether a PowerPoint file I downloaded from Gemini Notebook has real, editable text or only pictures, because Google's help page doesn't say which it gives you.
Steps, in order:
1. Fetch https://support.google.com/gemininotebook/answer/16757456 and quote, with today's date, what it says about downloading a slide deck as PowerPoint. If it now says whether the text is editable, tell me that first and quote it. If the page won't load, say so and don't guess.
2. Write check_pptx.py using only Python's standard library (zipfile and xml.etree, no installs). It takes one .pptx path and goes through the slides in the deck's real order (the p:sldIdLst in ppt/presentation.xml, matched through ppt/_rels/presentation.xml.rels, never sorted by file name, so slide 10 doesn't come before slide 2). For each slide it prints the slide number, how many runs of text it has (every a:t element anywhere on the slide, including shapes, tables and groups, but skipping runs that are only spaces, text inside a:fld fields, and the slide-number, footer and date placeholders), the first 60 characters of that text, how many pictures it has (p:pic), whether the slide background is a picture (a:blipFill inside p:bg), and a verdict: "editable text found" or "no editable text".
3. Treat the file as untrusted: open it read-only, read each part in memory and never extract the zip to disk, refuse any part bigger than 50 MB uncompressed, refuse any XML part that declares a DOCTYPE (a real .pptx never does), never run anything inside it, don't follow external links, and stop with a clear message if it isn't a valid .pptx.
4. Show me how to run it on Windows and on a Mac, with my own file path, and explain the output in plain words.
5. Remind me that a picture-only slide can still be used to show, but its words can't be changed in PowerPoint.
Safety: write only check_pptx.py; the script opens my file read-only and never changes, uploads or sends it anywhere; don't run it on my file for me unless I ask.
Output: check_pptx.py, then a three-line how-to.
