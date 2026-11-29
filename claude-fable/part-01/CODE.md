# Full code: Claude Fable 5.2: What's New, What It Costs and Who Should Use It

The checklist and the Claude Code lines from this video, written from Anthropic's pricing page, help pages, model docs and Claude Code docs (checked 2026-11-28). They were written from the docs, not run for this video.

### 1. claude-fable-checklist.md
```
# Claude Fable 5.2 checklist (facts checked 2026-11-28)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## What it is
- [ ] Claude Fable 5.2, released November 9, 2026. Anthropic's docs: "For demanding reasoning and long-horizon agentic work" and "Anthropic's most capable model open to all customers".
- [ ] Typical uses (Anthropic): "agent sessions that run for hours, multistep deep research, and analysis carried through to a finished document, spreadsheet, or deck".
- [ ] Anthropic's advice: "start with Claude Opus 5.5 for most workloads". Move up to Fable when Opus 5.5 at a higher effort still falls short.
- [ ] Mythos 5.2 is "the same model as Claude Fable 5.2", for those verified through Anthropic's verification programs.

## What's new in 5.2 (Anthropic's words)
- [ ] "improvements in areas like coding, reasoning, and vision"
- [ ] Output "up to 30% faster than Claude Fable 5.1"
- [ ] API price down from $10 / $50 (Fable 5.1) to $8 / $40 per million tokens
- [ ] Thinking is always on and can't be turned off. Effort is the dial: low, medium, high, xhigh, max. Starts at high on the API, medium in Claude Code.

## Plans (when checked, November 28, 2026: https://claude.com/pricing)
- [ ] Free: no Fable.
- [ ] Pro ($20 a month billed monthly, or $17 a month billed yearly): Fable is outside your usage limits and paid with usage credits ("billed at standard API rates").
- [ ] Max ($100 a month) and Ultra ($200 a month): Fable included, up to 50% of your weekly usage limits at no extra cost, with a weekly limit just for Fable.
- [ ] Team and Enterprise: premium seats like Max and Ultra; standard seats pay with usage credits (Enterprise: if the organization has enabled them).
- [ ] The launch-week offer that included Fable on Pro ended November 16, 2026.
- [ ] API: Fable 5.2 $8 per million input tokens, $40 per million output tokens. Opus 5.5 $4 / $20.

## Switch to it
- [ ] Claude app (web or desktop, Windows or Mac): click the model name next to the send button to open the model picker, choose Fable 5.2 (or More models). Click Effort; the suggested level is marked Default.
- [ ] You can change the model or effort at any point; it applies from Claude's next reply.
- [ ] On Pro: turn on usage credits in Settings, then Usage. Set a monthly spending cap with Adjust limit.
- [ ] Claude Code: /model fable (needs Claude Code v2.1.321 or later). Won't switch? In a new terminal window: claude update
- [ ] In Claude Code, "Requires usage credits" next to Fable means it bills your credits. In interactive sessions it can ask first; in -p mode the docs say it bills without asking.

## Its limits (Anthropic's words)
- [ ] "Using Fable models requires 30-day data retention for safety monitoring by default."
- [ ] "Many queries on topics including biology and cybersecurity will instead receive a response from Opus models."
- [ ] No claim from Anthropic about building websites.

Sources: claude.com/pricing ; support.claude.com/en/articles/15424964 ; support.claude.com/en/articles/12429409 ; support.claude.com/en/articles/17506494 ; support.claude.com/en/articles/8664678 ; platform.claude.com/docs/en/about-claude/models/overview ; platform.claude.com/docs/en/models/fable-5-2/overview ; anthropic.com/claude/fable ; anthropic.com/claude-fable-and-mythos-5-2 ; code.claude.com/docs/en/model-config
```

### 2. claude-code-fable-lines.txt
```
# Claude Code lines for Fable 5.2, from Anthropic's Claude Code docs (model-config), checked 2026-11-28.
# Written from the docs, not run for this video. Read every line before you use it.
# Fable is not on the Free plan. On Pro and standard seats it bills usage credits.
# Not installed yet? See the Claude Code for Beginners playlist linked in the description.
# Windows: PowerShell. Mac: Terminal. The lines starting with # are notes for you: don't type them.

# 1. Fable 5.2 needs Claude Code v2.1.321 or later. Type this in the terminal (not inside Claude Code) to update:
claude update

# 2. Start Claude Code on Fable (the docs' own example):
claude --model fable

# 3. Already inside Claude Code? Switch to Fable now, typed where you'd type a message:
/model fable

# 4. Or open the model picker. If it shows "Requires usage credits" next to Fable, Fable bills your credits:
/model
```
