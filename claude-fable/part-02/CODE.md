# Full code: Claude Fable vs Opus: When Anthropic's Top Model Is Worth Double

The checklist from this video, written from Anthropic's pricing page, model docs, launch post and help pages (checked 2026-11-28). It was written from the docs, not run for this video.

### 1. fable-vs-opus-checklist.md
```
# Claude Fable 5.2 vs Opus 5.5 checklist (facts checked 2026-11-28)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Who picks which (Anthropic's advice, with our plain words)
- [ ] Most work: start with Opus 5.5. Anthropic: "start with Claude Opus 5.5 for most workloads".
- [ ] Move up to Fable 5.2 for "demanding reasoning and long-horizon agentic work, or when your evals on Claude Opus 5.5 at higher effort still fall short".
- [ ] On Max or Ultra, trying Fable uses your weekly limit, not extra money. On Pro, every Fable job is paid from usage credits.

## API prices per million tokens (when checked, November 28, 2026: https://platform.claude.com/docs/en/about-claude/pricing)
- [ ] Fable 5.2: $8 input, $40 output. Opus 5.5: $4 input, $20 output. Per token, Fable was double.
- [ ] Cache writes: Fable $10 (5-minute) and $16 (1-hour); Opus $5 and $8.
- [ ] Cache hits: $0.20 on both (Fable 0.025x its input price, Opus 0.05x). Cached input costs the same on both.
- [ ] Batch processing (jobs that can wait): 50 percent off input and output. Fable $4 / $20, Opus $2 / $10.
- [ ] Fast mode (up to 2.5x higher output speed): Fable $16 / $80, Opus $8 / $40. Not available with batch processing.
- [ ] Default effort on the API: Fable 5.2 high, Opus 5.5 medium. In Claude Code, both start at medium.

## Anthropic's own figures (launch post, November 9, 2026; "highest-available effort unless otherwise noted")
- [ ] Humanity's Last Exam (with tools), "a test of expert-level academic knowledge and reasoning": Fable 5.2 74.2%, Opus 5.5 67.7%.
- [ ] Chartography (no tools), how accurately a model makes sense of charts and figures: Fable 5.2 73.4%, Opus 5.5 64.4%.
- [ ] "At Low effort, Fable 5.2 matches Opus 5.5's top score for less than one-tenth of the cost per task." (Humanity's Last Exam)
- [ ] Chartography: Fable 5.2 at Medium effort 66.4%, ahead of Opus 5.5 at Max effort (64.4%), "for less than one-tenth of the cost per task."
- [ ] These are Anthropic's tests of its own models. Test your own job before you decide.

## Questions that go to an older Opus
- [ ] "When a query is blocked, users will instead receive a response from Opus 4.8 for cybersecurity and Opus 5 for biology."
- [ ] Claude Code: "Fable models and Opus 5.5: biology-flagged requests re-run on Opus 5, and cybersecurity-flagged requests re-run on Opus 4.8."
- [ ] "Using Fable models requires 30-day data retention for safety monitoring by default."

## Your plan
- [ ] Free: no Fable.
- [ ] Pro: Fable models "run on pay-as-you-go usage credits", "billed at standard API rates".
- [ ] Max and Ultra: "You can use up to 50% of your weekly usage limits on Fable models at no extra cost." They "use them faster than other Claude models".
- [ ] At your Fable limit: keep using Fable with usage credits, or switch to another Claude model.
- [ ] Team and Enterprise: premium seats like Max and Ultra; standard seats pay with usage credits.

## Test it on one real job (nothing private in it)
- [ ] Run it on Opus 5.5 at xhigh (extra high), then at max. Save each result.
- [ ] Our suggestion, not Anthropic's: run the same job on Fable 5.2 at medium first. If it beats your best Opus result, it may cost less per job. If not, try high and compare again. (Fable's default is high on the API, medium in the Claude app and Claude Code.)
- [ ] Claude app (web or desktop, Windows or Mac): click the model name next to the send button, choose the model, then click Effort and choose a level. It applies from Claude's next reply.
- [ ] On Pro each Fable run uses usage credits, so keep the test job small. On Max or Ultra it comes out of your weekly limit, which Fable uses faster.

Sources: platform.claude.com/docs/en/about-claude/pricing ; platform.claude.com/docs/en/about-claude/models/overview ; platform.claude.com/docs/en/about-claude/models/choosing-a-model ; anthropic.com/claude-fable-and-mythos-5-2 ; anthropic.com/claude/fable ; code.claude.com/docs/en/model-config ; support.claude.com/en/articles/15424964 ; support.claude.com/en/articles/12429409 ; support.claude.com/en/articles/8664678 ; claude.com/pricing
```
