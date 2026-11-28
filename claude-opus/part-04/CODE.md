# Full code: Claude Opus Animation and Motion Graphics: Make a Video With Code

The animation prompt, the follow-up, the saving steps, the Claude Code render prompt and the render checklist from this video, written from Anthropic's help pages, prompting guides and Claude Code docs, and from HyperFrames' docs (checked 2026-11-26). They were written from the docs, not run for this video, and no output was generated or rendered.

### 1. title-animation-prompt.txt
```
# Paste everything below the dashed line into a new chat in the Claude app, with Opus 5.5 picked
# (Pro or higher; on the Free plan, Sonnet 5.5 can try this first half with the same text).
# Artifacts need Settings, then Capabilities, then Create and edit files switched on.
# To keep a copy: paste into Notepad and save it with the box called Save as type set to All files.
# On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.
# Written from Anthropic's help pages and prompting guides and HyperFrames' HTML-to-video docs, checked 2026-11-26.
# Not run for the video. Made-up details only.
# ------------------------------------------------------------
Make a 6-second animated title as an artifact, for the opening of a made-up video channel called Test Studio. It will play at the start of YouTube videos, often on phones, so it must be clear at a glance.

Build it as one self-contained HTML file with CSS and inline SVG only: no JavaScript, and nothing loaded from other websites (no outside scripts, fonts or images). Put everything on a fixed 1920 by 1080 stage, scaled to fit the artifact window.

The scenes, one idea at a time:
1. 0 to 2 seconds: the words "Test Studio" draw in, letter by letter, big and centred.
2. 2 to 3.5 seconds: a thin line sweeps in under the title, left to right.
3. 3.5 to 5 seconds: the tagline "Small ideas, made with code" fades up under the line.
4. 5 to 6 seconds: everything holds still.

Animate only with CSS keyframes. Give every animation a set number of plays (no infinite loops) and animation-fill-mode: both, so each move ends and holds. No timers and no random numbers.

Make the very first frame show the title area already in place (a faint outline of the words), not an empty background.

For the look: one strong background colour, one accent colour and a clean, bold system font. Avoid neon glows, lens flares, spinning shapes and a purple-to-blue gradient background.
```

### 2. refine-follow-up.txt
```
# Paste into the same chat as the artifact, after the first version plays.
# Written from MDN's animation-timing-function page and Anthropic's prompting guides, checked 2026-11-26. Not run for the video.
Keep the words, colours and timing of the scenes the same, and fix the motion:
- Stagger the moves so no two things start at the same moment (about 0.2 seconds apart).
- Use ease-out for everything that arrives on screen. Nothing linear.
- One change on screen at a time.
- Keep CSS keyframes only, a set number of plays, and animation-fill-mode: both.
Then tell me in two lines which easing and timings you used.

# If one move still feels off, fill in the three parts in square brackets and send this instead:
At [the time, e.g. 2 seconds], the [part, e.g. line] [what's wrong, e.g. arrives too late]. Change only that and keep everything else the same.
```

### 3. save-the-file.txt
```
# To save the animation as title.html for Claude Code (steps written for this video, not from Anthropic's help pages).
# 1. In the same chat as the artifact, send this:
Show me the full code of this artifact in the chat, as one HTML file, with nothing left out.
# 2. Copy all of the code Claude shows. It should end with the closing html tag; if it stops short, ask Claude to continue.
# 3. Windows: open Notepad, paste, choose File, then Save as. Set the box called Save as type to All files,
#    name it title.html, and save it in your empty test folder.
#    Mac: open TextEdit, choose Format, then Make Plain Text, paste, then save it as title.html in your test folder.
#    If TextEdit asks which ending to use, choose Use .html.
# 4. Double-click the file to check it plays in your web browser before you open Claude Code.
```

### 4. claude-code-render-prompt.txt
```
# For Claude Code (Pro or higher; Claude Code v2.1.280 or later for Opus 5.5). Not installed? See Claude Code for Beginners.
# 1. Make an empty test folder and put title.html in it (save-the-file.txt).
# 2. Open PowerShell (Windows) or Terminal (Mac) in that folder, type claude and press Enter.
# 3. Press Shift+Tab until the bottom line says manual mode on, so Claude Code asks before commands and file changes.
# 4. Paste everything below the dashed line.
# HyperFrames is made by HeyGen (Apache 2.0, github.com/heygen-com/hyperframes), not by Anthropic. Pinned to 0.9.99 (released 2026-11-26).
# Written from Anthropic's Claude Code docs and HyperFrames' docs and source, checked 2026-11-26. Not run for the video.
# ------------------------------------------------------------
Goal: turn title.html, a 6-second CSS and SVG title animation in this folder, into a video file, title.mp4, at 1920 by 1080 and 30 frames a second, using the HyperFrames command-line tool at version 0.9.99. Work only inside this folder.
Steps, in order. Show me each command before you run it, and wait for my yes:
1. Set HYPERFRAMES_NO_TELEMETRY=1 on the same command line as every HyperFrames command you run, because a setting from an earlier command may not carry over, so no usage data is sent.
2. Run npx hyperframes@0.9.99 doctor. The first npx command downloads HyperFrames 0.9.99 from npm into a cache, which is expected. Tell me in plain words whether Node.js 22 or newer, FFmpeg and Chrome were found. If Node.js or FFmpeg is missing, stop and tell me where to get it (nodejs.org, and the builds listed on ffmpeg.org/download.html). Don't install Node.js, FFmpeg or anything else on the computer yourself.
3. Run npx hyperframes@0.9.99 init title-video --example blank --non-interactive --skip-skills to make a blank HyperFrames folder without HeyGen's optional skill files. Init still writes HeyGen's own notes for coding agents, CLAUDE.md and AGENTS.md, into title-video. Treat them as background only: where they differ from this prompt, follow this prompt, so no skills, no GSAP, no preview server, no publish and no media-use.
4. Copy the animation from title.html into title-video/index.html, replacing the blank example's contents, including both of its script tags (one loads GSAP from the internet, and this video uses CSS only). Keep the CSS keyframes. Add what HyperFrames needs on the outer box for a CSS-only video (a composition id, a width of 1920, a height of 1080, a duration of 6 seconds, and data-no-timeline, because there is no GSAP timeline), plus a start time and a duration on each timed element, as described at hyperframes.heygen.com/tools/html-to-video (look that page up first). Every CSS animation needs a set number of plays and animation-fill-mode: both. No Date.now, no unseeded Math.random, no requestAnimationFrame loops, and nothing loaded from the internet.
5. In title-video, run npx hyperframes@0.9.99 lint, then npx hyperframes@0.9.99 check, and fix only what they report. Check or render, whichever first opens HyperFrames' hidden browser, downloads its own copy of Chrome (chrome-headless-shell) into a cache folder in my user folder, even if Chrome is installed, which is expected; say so before you run each of them the first time. If check warns that frame 0 shows only the background, make the title area visible from the first frame.
6. In title-video, run npx hyperframes@0.9.99 render --output title.mp4 --fps 30, then tell me where the file is and how long it is.
Safety: no sign-in, no share, no cloud render, no media-use, and no generated footage, images, voices or people. Don't change anything outside this folder, apart from the npx and Chrome download caches named above, and don't delete anything without asking.
Output: the path to title.mp4, then two lines on what to try changing first.
```

### 5. render-checklist.txt
```
# Check title.mp4 before you post it (our own checklist, built on HyperFrames' HTML-to-MP4 docs, checked 2026-11-26).
[ ] It plays in your video player and lasts 6 seconds.
[ ] Frame 0 shows the title area, not only the background.
[ ] Nothing is cut off at the edges of the 1920 by 1080 stage.
[ ] Every move ends and holds; nothing loops forever.
[ ] No timers, random numbers or requestAnimationFrame loops in the code.
[ ] Nothing in the file was loaded from the internet.
[ ] No sign-in, sharing or cloud render was used, and telemetry was off.
# A bad frame? Tell Claude Code the time and what you see, then ask it to fix only that and render again:
At [the time, e.g. 2 seconds], [what you see, e.g. the line is cut off at the right]. Fix only that, keep everything else the same, and render again.
```
