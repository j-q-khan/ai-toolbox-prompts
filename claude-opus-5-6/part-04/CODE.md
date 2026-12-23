# Full code: Claude Computer Use with Opus 5.6: What It Can Now Finish on Its Own

The checklist the build prompt works from, written from Anthropic's launch post and its computer-use help page (checked 2026-12-23). Nothing here was run for this video.

### first-safe-computer-use-task.md
```
# First safe computer-use task (facts checked 2026-12-23)

For Claude computer use with any model, including Claude Opus 5.6. Written from Anthropic's launch post
(Dec 21, 2026) and the help page "Let Claude use your computer in Cowork" (fact rows in brackets).
Setup (turning computer use on) is in the video "Claude Computer Use: Let Claude Control Your Computer,
Safely": https://youtu.be/P294T3y68vA

## 1. Can you use it?
- [ ] Plan: Pro, Max or Ultra, in the Claude desktop app or Claude Code. Team and Enterprise: beta, and
      the organisation owner has to turn it on. (4.2, was so when checked, 2026-12-23)
- [ ] Desktop app on macOS or Windows, updated. macOS 15 or later can use windows in the background;
      Team and Enterprise need macOS 14 or later. (4.3)
- [ ] The help page names no model: Opus 5.6 changes what Claude can finish, not where it's offered. (0.16)

## 2. Pick a low-stakes first job
- [ ] Use an app you trust, for a simple job, where nothing is lost if it goes wrong. (4.7)
- [ ] Not banking, healthcare or government apps. (4.7)
- [ ] No passwords, card numbers or trading. Claude is trained to avoid them, but Anthropic says those
      guardrails "aren't absolute". (4.7)
- [ ] Prefer a job with no built-in link (connector): when a connector fits, Claude uses that instead,
      and screen work is slower than connectors. (4.1, 4.9)
- [ ] Tell Claude what "done" looks like, and to stop and ask before it sends, buys, deletes or shares.

## 3. Before you start
- [ ] Shut private files and windows: screenshots are saved with the chat. (4.7)
- [ ] Keep the computer awake and the desktop app open. (4.9)
- [ ] Know how to stop it: press Stop in the chat, task or session; Escape when it has full screen
      control. (4.6)

## 4. Allowing apps
- [ ] Claude asks before each app. Approval lasts until the session ends, after 2 hours idle, or 24 hours
      at most. (4.5)
- [ ] Browsers and many investment, trading and crypto apps are view only; terminals and code editors
      are click and scroll, no typing; music, video-streaming and e-book apps are off-limits. (4.5)
- [ ] Leave "Full control" (under "How Claude uses the apps you allow") off for a first job. (4.5)

## 5. While it works
- [ ] Watch the whole first run. "Start with apps you trust and monitor Claude's work, especially early
      on." (4.7)
- [ ] There is no sandbox between Claude and your apps. It can open, change or delete files through an
      app you've allowed, outside your connected folders, and Cowork's deletion protection doesn't
      cover it. (4.7, 4.8)
- [ ] A link it clicks in one app can open another app (a web browser, for example) without asking. (4.8)

## 6. If it's slow or stuck
- [ ] Slow is normal: in Anthropic's own jigsaw test, Opus 5.6 took 13 to 17 minutes a run. (4.10)
- [ ] Complex, many-step jobs may need a second attempt. (4.9)
```
