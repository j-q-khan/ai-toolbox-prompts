# Claude build prompt: DaVinci Resolve AI Tools: What's Free and What Needs Studio 21

Part 1 of the DaVinci Resolve with AI series. This has Claude Code (Anthropic's coding tool) build you a small "free or Studio?" checker: one HTML page you open in your browser, where you tick the AI tools you want and type your graphics card's memory, and it tells you which ones the free version of DaVinci Resolve has, which need DaVinci Resolve Studio, and whether your card meets Blackmagic's 16 GB line for advanced AI tools. It uses only the table you paste in, makes no web calls and needs no account or key. Written 2026-12-08 from Blackmagic's 21.1 feature list and the Studio 21.2.1 readme; nothing here was bought, installed or run for the video. Blackmagic calls its list "a general indication of differences": re-check it on Blackmagic's site before you buy. Copy everything between the two lines into Claude Code, in an empty folder.

---

Build me a "DaVinci Resolve AI tools: free or Studio?" checker as a single file named resolve-free-or-studio.html, with plain HTML, CSS and JavaScript in that one file, no libraries, no build step and no network requests. I'll open it by double-clicking it.

What it does:
1. A tools table I can edit on the page, saved in the browser's localStorage so it survives a reload, with a "Reset to the checked list" button. Each row has: the tool's name, the group (Editing, Color, Audio, Subtitles, Other), the desktop value ("Yes" means in the free version, "Studio" means DaVinci Resolve Studio only), the date it was checked, and the source URL as a link. Start with these rows, all checked on 2026-12-08, all from https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf (Blackmagic's 21.1 feature list):
   - Yes: Auto Color (Color), Shot Matching (Color), Gyroscopic Stabilization (Other), Dialogue Leveler (Audio), Subtitles, typed or imported (Subtitles).
   - Studio: Magic Mask (Color), UltraNR Noise Reduction (Color), SuperScale (Other), IntelliScript (Editing), IntelliSearch (Editing), IntelliCut (Editing), Multicam SmartSwitch (Editing), Smart Reframe (Editing), Voice Isolation (Audio), Music Remixer (Audio), Dialogue Separator (Audio), Dialogue Matcher (Audio), Fairlight Audio Assistant (Audio), Speech Generator (Audio), Voice Convert (Audio), Subtitles and Transcriptions from Audio (Subtitles), Subtitle animation (Subtitles), AI Assistants (Other), Scripting API (Other).
2. A checkbox beside each tool: "I want this".
3. A number box: "Your graphics card's memory in GB" (on a Mac, your computer's memory), and a choice of Windows, Mac or Linux.
4. A result panel that updates as I tick:
   - "In the free version:" the ticked tools marked Yes.
   - "Needs DaVinci Resolve Studio:" the ticked tools marked Studio, and if there are any, the line "Studio was $295 on Blackmagic's store page when checked on 2026-12-08 (https://www.blackmagicdesign.com/products/davinciresolve/studio). Check today's price there."
   - A memory line: Blackmagic's Studio 21.2.1 readme asks for "At least 16 GB VRAM for advanced AI tools" on Windows and Linux and "At least 16 GB for advanced AI tools" on a Mac (https://www.blackmagicdesign.com/support/content/readme/26c0f3fee6c042a09b025c5d14accb01, checked 2026-12-08). If the number I typed is under 16, say "Under Blackmagic's 16 GB line for advanced AI tools: check this before you buy." If it is 16 or more, say "Meets Blackmagic's 16 GB line." If it's blank, say "Type your card's memory to check it."
   - If nothing ticked needs Studio, say "Everything you ticked is in the free version, by this list."
5. A footer: "From Blackmagic's 21.1 feature list, which Blackmagic calls a general indication of differences. Not live data. Re-check the list and the price on Blackmagic's site before you buy."

Keep it readable on a phone, with large text. Don't add tools I didn't list, don't guess a value for any tool, and don't say any tool works or doesn't work on a given card: only compare the number with the 16 GB line. When it's built, tell me how to open it, then show me what it says for this test: Magic Mask, Auto Color and Voice Isolation ticked, Windows, 8 GB. It should list Auto Color as free, Magic Mask and Voice Isolation as Studio with the price line, and the under-16 GB warning.

---
