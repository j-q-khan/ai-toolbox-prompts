# Claude Opus 5.6 or Claude Sonnet 5.6: which one is for me? (facts checked 2026-12-21, Anthropic's own pages only)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## What they cost
- [ ] API, per million tokens: Opus 5.6 $4 in / $20 out; Sonnet 5.6 $2 in / $10 out (unchanged from Opus 5.5 and Sonnet 5.5). Batch API: half price.
- [ ] Anthropic's worked coding session (50,000 tokens in, 15,000 out): $0.50 of Opus 5.6 tokens; the same counts at Sonnet 5.6 prices come to $0.25 (our sums; real token counts can differ by model).
- [ ] Claude apps: the Free plan gets Sonnet 5.6 by default; every paid plan gets both.

## How they score (Anthropic's own tests, highest effort where reported)
- [ ] Coding (Terminal-Bench 4.1): Opus 73.0%, Sonnet 67.9%.
- [ ] Harder coding (FrontierCode 2.0 Main): Opus 57.6%, Sonnet 52.1%.
- [ ] Business workflows (AutomationBench 1.5): Opus 63.0%, Sonnet 50.0%.
- [ ] Robotics (RoboDojo Sim, Anthropic's own runs): Opus 82.2%, Sonnet 59.6%.

## Which fits me
- [ ] I mostly chat, write or work through documents and slides: Sonnet 5.6 (Anthropic's examples: 94% of planted errors found in 540 pages; all 1,048 slide edits right).
- [ ] I run long coding jobs, design work, or let Claude control a computer: Opus 5.6 (Anthropic's examples: a Linux desktop inside a browser tab; a circuit board that doubles as a motor).
- [ ] I build on the API: start with Opus 5.6, test Sonnet 5.6 (or a lower effort) on the same job, and compare the cost per finished task, as Anthropic's pricing page advises.

## The catch
- [ ] Some blocked biology, cryptography and advanced-math requests are passed to an older Claude model (Opus 5 or Opus 5.5; Sonnet 5.5). Anthropic calls these safeguards conservative for now.
- [ ] Anthropic says Sonnet 5.6 pulls more tools into its context and costs around 10% more at default levels in Claude Code.
- [ ] Prices and plans change: check https://platform.claude.com/docs/en/about-claude/pricing and https://claude.com/pricing first.
