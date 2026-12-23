# Full code: Claude Opus 5.6 Blocked Your Request? Why Claude Safeguards Flag It and What to Do

The checklist the build prompt works from, written from Anthropic's launch post, its December 18 safeguards post and its help pages (checked 2026-12-23). Nothing here was run for this video.

### what-to-do-when-claude-switched-or-stopped.md
```
# What to do when Claude switched or stopped (facts checked 2026-12-23)

For Claude Opus 5.6, Opus 5.5 and Opus 5. Written from Anthropic's launch post, its December 18 safeguards post
and the help page "Why Claude switched models in your conversation with Opus models" (fact rows in brackets).
This checklist never helps you get around a safety check, and takes no side on whether the rules are right.

## 1. See what happened
- [ ] Look at the label on the answer: it names the model that wrote it. Claude also shows a notice when it
      switches. (3.9; the notice's exact wording isn't on any Anthropic page.)
- [ ] Switched to an older model, or stopped? Paused, if you turned the switch setting off (section 3). (3.12)

## 2. The six areas (help page, checked 2026-12-23)
| Area | What happens |
|---|---|
| Offensive cybersecurity (attacks on computers) | Switched to Opus 4.8 |
| Dual-use biology (biology that could cause harm) | Switched to Opus 5 |
| Cryptanalysis research (breaking codes); can reach into maths and theoretical computer science | Usually switched to Opus 5.5 |
| Pretraining research (the first stage of building large language models) | Switched to Opus 5.5 |
| Images and other visuals in Claude's answers (Opus 5.6 only) | Stopped, no older model |
| Reasoning extraction (the help page calls it distillation) | Blocked outright, no older model |
- Anthropic says agentic coding and traditional machine learning work should not be affected, everyday health
  and educational questions usually work, and asking Claude to explain its reasoning is not affected. (0.3, 3.4)
- Anthropic's launch post calls the safeguards "conservative" for now and says they "might prevent some users
  from doing valuable work". Its chart: cybersecurity and biology under 0.5% of sessions; cryptanalysis, pretraining and images under 0.1%. (3.6, 3.8)
- Users on Hacker News report ordinary work caught too: number theory, combinatorics, revising a maths paper,
  factoring puzzles, a published sieve algorithm, a family tree, 3D-renderer crash logs, personal server settings,
  an invoice's VAT number, long agent runs stopped mid-task. Users' reports, not verified; no page says why. (3.15, 3.16)

## 3. The switch setting, both ways
- [ ] Settings > Capabilities > "Switch models when a message is flagged". In Claude Code: Config > MODEL & OUTPUT. (0.2)
- [ ] On (the default the first time you pick Opus 5.6, 5.5 or 5): a flagged message goes to the older model
      on its own. (3.12)
- [ ] Off: a flagged request pauses the conversation. You can edit and retry on Opus 5.6, 5.5 or 5, or send it
      to a less capable model yourself. (3.12)
- Either way the safety check still applies; the setting only decides switch or pause.

## 4. Honest next steps
- [ ] Say plainly what you're doing and why, by editing your message. Honest context, never a disguise; it may
      not change the result. (3.10)
- [ ] Don't switch back to Opus 5.6 and send the same thing again: the help page says it may switch again. (3.10)
- [ ] If an image was stopped and an edited retry is stopped again, the help page says an earlier image may be
      the cause and suggests a new chat without it. (3.10)
- [ ] Pick another model in the model menu, next to the send button. The older models have their own checks too. (1.5, 3.10)
- [ ] A wrong block? Use "Send feedback". Anthropic: "report it so we can keep improving." (3.6, 3.11)
- No appeal process is described on Anthropic's pages. Verification programs exist for organisations
  (Cyber Verification Program, Life Sciences Verification Program), not for one person's one-off block. (3.11)

## 5. Before your next request
- [ ] After a switch, the model menu stays on the older model until you change it. Check it by the send button.
      When an answer's label says Opus 5.6, you're back on it. (3.9)

Covers Claude on the web, mobile, Desktop, Cowork, Code, Design, Claude for Microsoft 365, Claude Tag and
Claude Science. (3.13)
```
