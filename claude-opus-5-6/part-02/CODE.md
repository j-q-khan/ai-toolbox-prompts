# Full code: Claude Opus 5.6 3D Builds: Turn a Description Into a 3D Print

The prompt sheet the description links to, written from Anthropic's 3D Builds article and help page, checked 2026-12-23. Nothing was generated or printed for this video.

### claude-3d-builds-prompt-sheet.md
```
# Claude 3D Builds: a prompt sheet for a printable part (facts checked 2026-12-23)

3D Builds is a beta artifact type in Claude, on the Pro, Max and Ultra plans when checked.
Each design counts toward your plan's usage limits and uses more than a typical chat.

## Before you start
- [ ] Settings > Capabilities: "Cloud code execution and file creation" on (called "Create and edit files" in the newer layout).
- [ ] On the web or Claude Desktop: hover over "Your library" or "Artifacts", click "+", choose "3D Builds" (maybe under "More").
      Or, in any chat, ask Claude to use 3D Builds.

## The prompt (fill in the brackets)
Use 3D Builds to design [the thing] for [what it's for].
It has to fit [the sizes it must fit, with units, e.g. a desk edge 30 mm thick].
I'll make it with [how you'll make it, e.g. a home 3D printer, or wood from a hardware store].
Before you start, ask me anything you need to know, and tell me which parts are weakest.

## The three things Anthropic's help page asks for
1. What the object is for.
2. Any sizes it has to fit (measure the real thing).
3. How you plan to make it.

## After the first design
- [ ] Change: click or circle the spot and describe the change. Parts: choose a part and type a new value.
- [ ] Measure the sizes. Section to look inside. Explode to see the pieces.
- [ ] Stress test (ask for one in the chat): an early estimate of where a part might bend or break.
      One part at a time; it doesn't account for joints, tipping or sudden impacts.
      A design that passes can still fail.
- [ ] Build it > choose your printer > Download 3MF > open it in your slicer > check settings, and turn on supports if needed.
- [ ] Other programs: Share > Export: STL (shape only), 3MF (colours and print settings), STEP (other CAD programs).

## Safety and limits
- [ ] Holds weight or affects safety: test the printed parts in real life too.
- [ ] Could hurt someone if it fails: have a qualified person review it.
- [ ] Claude is designed to decline weapons or weapon parts (including replicas, props and scale models) and copyrighted characters.
- [ ] Private design: share an STL or 3MF, not a STEP file (a STEP export may keep data from deleted parts).
```
