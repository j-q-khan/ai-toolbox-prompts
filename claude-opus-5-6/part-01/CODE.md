# Full code: Claude Opus 5.6 vs 5.5: What It Can Do Now, with Real Examples

The prompt sheet the build prompt works from, written from Anthropic's launch post, docs and help pages (checked 2026-12-23). Nothing here was run for this video.

### opus-5-6-prompt-sheet.md
```
# Claude Opus 5.6 prompt sheet (facts checked 2026-12-23)

Seven prompts to try Opus 5.6 this week. Each rests on something Anthropic's own pages say it does
better than Opus 5.5 (the fact row is in brackets). The prompts are ours, not Anthropic's.
Use only your own files and ideas. Check every result yourself.

## Before you start
- [ ] Opus 5.6 is on every paid Claude plan (claude.com/pricing lists Opus on Pro, Max, Ultra, Team and Enterprise,
      not Free). Pick it with the model name next to the send button; "More models" lists the rest.
- [ ] Effort is in the same menu: Low, Medium, High, Extra high, Max. The app marks one level "Default".
      Higher takes longer: one testing site timed a task at about 26 minutes on Max, 4.6 on Medium.
- [ ] Thinking can't be turned off for Opus 5.6 in Claude.

## The 7 prompts
1. Check its work (1.7)
   "Before you answer, check your work against everything I asked for, and tell me what you checked and what you couldn't."
2. How long will it take? (1.12)
   "Before you start, tell me roughly how long this will take you, and what you'll need from me."
   Anthropic: the figure is rough and usually assumes Claude does the work.
3. A 3D scene, written as code (1.9)
   "Build an interactive 3D scene of [your idea] as a single web page I can open in my browser."
4. An animated explainer (1.9)
   "Make an animated explainer that shows how [something you know well] works, step by step, as one web page."
5. How parts fit together (1.8, 1.9)
   Attach a photo or sketch of your own parts: "Explain how these parts fit and work together, and what could go wrong."
   For a real part, test it before relying on it.
6. Check in on long jobs (1.21)
   "Work through this in stages. After each stage, stop and show me what you did before going on."
   (One reviewer's run rewrote 27 courses before checking in.)
7. Better visuals (1.13)
   Add this line to any visual prompt: "Make visuals look better."
   Anthropic found it improved most visuals, but used 15-40% more output and took considerably longer.

## Good to know
- It is not an image or video model: it makes 3D scenes and animations by writing software. (1.9)
- It writes more concisely than Opus 5.5; in rare cases too tersely for detailed work. Ask for detail when you need it. (0.10)
- It may look things up more than a task needs. Say how deep to go. (1.14)
- Some requests in sensitive areas (offensive cybersecurity, dual-use biology and others) are switched to an
  older Claude model or stopped. "Send feedback" if a block looks wrong. (0.2, 0.3)
- Every example in the video is its maker's own claim: Stripe and Cosmon on Anthropic's page, one developer's blog,
  one reviewer's newsletter. None was tested by us.
```
