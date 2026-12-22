# Full code: ChatGPT 6.3 Astra vs Claude Opus 5.6 and Fable 5.2: Which One for Which Job?

The checklist the build prompt works from. It was written from the makers' docs and the independent testers' pages (checked 2026-12-21). Nothing here was run for this video.

### which-model-for-which-job-checklist.md
```
# Which model for which job: GPT-6.3 Astra, Claude Opus 5.6, Claude Fable 5.2 (facts checked 2026-12-21)

Each line says who measured it. Different tests are never mixed. "Opus 5.5" means the test ran before Opus 5.6 came out (Dec 21, 2026).

## Pick by job
- [ ] Fix a bug someone reported with a screenshot -> Claude.
      Vals AI: Opus 5.5 70.2%, Fable 5.2 62.3%, GPT-6.3 Astra 43.1% (Dec 11, 2026).
- [ ] Build a web app with tests -> Astra.
      Vals AI: Astra 85.2%, Fable 83.5%, Opus 5.5 78.5% of checks passed (Vals ran Fable at High, Astra and Opus 5.5 at Max).
- [ ] Build an Excel financial model -> Astra, by less than a point.
      Vals AI: Astra 78.2%, Fable 77.4%, Opus 5.5 75.8%.
- [ ] Same result, less money and time -> Astra.
      Artificial Analysis, top setting, per task: Astra about $8.06, Fable about $32.63; Astra about 3 times faster.
      DataCamp Tetris test (Dec 12, 2026): both bug-free; Astra $1.02, Fable $3.60.
- [ ] Expert work in finance, strategy, law, engineering, economics, health -> Fable.
      Artificial Analysis job scores, top setting: Fable ahead of Astra in all six (strategy 71 vs 65).
- [ ] Anything with a recording or a video -> Astra.
      OpenAI: Astra analyses sound and uploaded video. Anthropic: every current Claude model takes text and images.
- [ ] Hardest work overall, newest model -> Opus 5.6 first.
      Artificial Analysis overall index: Opus 5.6 65, Fable 5.2 62, GPT-6.3 Astra 61.

## Each maker's own table (never merge them)
- Anthropic, Dec 21: Opus 5.6 beats Astra on Terminal-Bench 4.1, 73.0% vs 67.3%.
- OpenAI, Dec 11: Astra beats Opus 5.5 on all nine of its tests.
- Legal work: Artificial Analysis's legal job score has Fable ahead of Astra (65 vs 60), but each maker's own legal test shows its own model ahead, and those are different tests. No single legal winner.

## Where to start
- [ ] Start with Opus 5.6 (Anthropic: "start with Claude Opus 5.6 for most workloads").
- [ ] Step up to Fable 5.2 when Opus 5.6 at a higher effort still falls short (Anthropic's advice).
- [ ] Use Astra where its work can be run or checked, and add your own check where it can't (Vals AI).

## Price (developer rates, per million tokens, when checked Dec 21, 2026)
- Opus 5.6 and Opus 5.5: $4 in, $20 out.
- GPT-6.3 Astra and Fable 5.2: $8 in, $40 out. Above 272K input tokens, Astra's rate rises to $16 in and $60 out for the whole request; Claude keeps one price across 1M.

## Test it yourself
- [ ] One task of my own, the same request and files for all three.
- [ ] A check I can run: tests pass, numbers match, a checklist.
- [ ] Write down pass or fail, time, cost or usage, and what I fixed by hand.
```
