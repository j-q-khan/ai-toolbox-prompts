# Full code: Claude Opus Website and Game: Build Each From One Prompt

The website prompt, the game prompt, the fix-it message and the saving steps from this video, written from Anthropic's help pages on artifacts and its prompting guides (checked 2026-11-26). They were written from the docs, not run for this video, and no output was generated.

### 1. website-prompt.txt
```
# Paste everything below the dashed line into a new chat in the Claude app, with Opus 5.5 picked
# (Pro or higher; on the Free plan, pick Sonnet 5.5 and paste the same text).
# Artifacts need Settings, then Capabilities, then Create and edit files switched on.
# To keep a copy: paste into Notepad and save it with the box called Save as type set to All files.
# On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.
# Written from Anthropic's prompting guides, checked 2026-11-26. Not run for the video. Made-up details only.
# ------------------------------------------------------------
Build a one-page website for a made-up neighbourhood bakery called Test Bakery, as an artifact. It's for people on their phones deciding whether to visit, so the opening hours and the address matter most.

Put everything in one self-contained HTML file: the CSS and any JavaScript inside it, nothing loaded from other websites (no outside scripts, fonts or images), and draw any pictures with CSS or inline SVG.

Sections, in this order:
1. A top banner with the bakery's name, a one-line welcome and a button that jumps to the opening hours.
2. Three of today's bakes, each with a name, a one-line description and a made-up price.
3. Opening hours for each day of the week, with today's day picked out.
4. The address (123 Example Street) and a contact email (hello@example.com).

Make it work well on a phone screen and on a laptop, with text large enough to scan at a glance.

For the look: warm and handmade, with one strong main colour and one contrasting accent. Don't use a cream or off-white background, italic accent words in headlines, numbered section labels like 01 and 02, or pill-shaped buttons.

Use only made-up details, and no forms that send data anywhere.
```

### 2. game-prompt.txt
```
# Paste everything below the dashed line into the same chat, after the website (or into a new chat).
# Opus 5.5 on Pro or higher; on the Free plan, Sonnet 5.5 with the same text.
# When the game appears, click once inside it before you press a key, so the keys go to the game.
# Written from Anthropic's prompting guides, checked 2026-11-26. Not run for the video.
# ------------------------------------------------------------
Now build a small browser game as a new artifact, called Bakery Catch. Put it in one self-contained HTML file: the CSS and JavaScript inside it, nothing loaded from other websites (no outside scripts, fonts, images or sounds), and draw everything with shapes on a canvas.

How it plays:
1. A basket moves left and right along the bottom: arrow keys or A and D on a keyboard, or dragging on a phone screen. The arrow keys shouldn't scroll the page.
2. Loaves and buns fall from the top. Catching one scores a point, and letting a good one fall costs nothing. Burnt ones are dark brown: catching one costs a chance.
3. You start with three chances. Things fall a little faster every ten points.
4. Show the score and the chances left at the top, a start screen with the controls, and a game-over screen with the score and a Play again button.
5. Pause with the P key or a pause button.

Make it feel good to play: smooth movement, a small bounce when you catch something, and a clear flash when you lose a chance.

Keep it to one screen, and keep the code tidy, with comments, so I can ask for changes later. Don't save scores anywhere.
```

### 3. fix-it-message.txt
```
# Paste into the same chat as the artifact, and fill in the three parts in square brackets.
# Still broken after two tries? Click the model name next to the send button, set Effort to High, and send it again.
# If the artifact shows an error, look for the "Try fixing with Claude" button near the error message first.
Something's wrong: when I [what you did], I expected [what should happen], but [what happened instead]. Fix only that, keep everything else the same, and tell me in one line what you changed.

# Example, made up:
Something's wrong: when I tap the hours button on my phone, I expected it to jump to the opening hours, but nothing happens. Fix only that, keep everything else the same, and tell me in one line what you changed.

# For the look, in rounds (from Anthropic's Opus 5.5 prompting guide): ask which styles it used, then add the ones you don't like to the avoid list:
Which fonts, colours and layout patterns did you use? Then rebuild it without [the ones you don't like], and keep the sections and wording the same.
```

### 4. save-the-file.txt
```
# To keep the page or the game as a file on your computer (steps written for this video, not from Anthropic's help pages).
# 1. In the same chat, send this:
Show me the full code of this artifact in the chat, as one HTML file, with nothing left out.
# 2. Copy all of the code Claude shows. It should end with the closing html tag; if it stops short, ask Claude to continue.
# 3. Windows: open Notepad, paste, choose File, then Save as. Set the box called Save as type to All files,
#    name it bakery.html (or game.html), and save it in a folder you can find, like Documents.
#    Mac: open TextEdit, choose Format, then Make Plain Text, paste, then save it as bakery.html.
#    If TextEdit asks which ending to use, choose Use .html.
# 4. Double-click the file and it opens in your web browser. Only you can see it there.
# Sharing a link instead: on Pro, Max or Ultra, open the artifact, click Share, and under Who has access pick Anyone with the link.
```
