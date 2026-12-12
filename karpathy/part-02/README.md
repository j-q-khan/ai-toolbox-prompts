# A keep-or-discard loop you can run anywhere (Karpathy for Beginners, Part 2)

`keep_or_discard.py` is our own **toy**. It is not autoresearch and contains none of its code. It shows the one idea at the heart of Andrej Karpathy's autoresearch on a made-up problem:

1. Start from a baseline and score it (lower is better, like autoresearch's `val_bpb`).
2. Try one change.
3. If the score went down, keep the change. If it's equal or worse, throw it away.
4. Repeat.

In autoresearch the change is an A.I. agent editing `train.py`, the score comes from five minutes of training on an NVIDIA GPU, and "throw it away" is a `git reset`. Here the change is a nudge to one number and the score is a simple formula, so it runs in a moment on any computer. Nothing here was run for the video.

## What you need
- Python 3.8 or newer. Nothing to install: standard library only. No GPU, no account, no key, no internet.

## Run it
Windows (PowerShell) or Mac/Linux (Terminal), in the folder with the file:
```
python keep_or_discard.py
python keep_or_discard.py 50 7
```
The first number is how many tries (default 20), the second is the random seed (default 42). The same seed always gives the same run. On a Mac or Linux, use `python3` if `python` isn't found.

## What you'll see
A tab-separated log with one line per try, in columns modelled on autoresearch's `results.tsv`: `try`, `value`, `score`, `status` (`keep` or `discard`) and `description`. The first line is the `baseline`. The last line says how many tries were kept and the best score found. Kept tries usually get rarer as the number closes in on the best value, much like the few "Kept" points on autoresearch's progress chart.

## Try this next
- Change `HIDDEN_BEST` or the formula in `score()` and watch the loop find the new best.
- Change the size of the nudge (`rng.uniform(-1.0, 1.0)`): too small and it crawls, too big and most tries get thrown away.

## The real thing (linked, not copied)
- autoresearch, by Andrej Karpathy (its README says MIT; the repo has no licence file): https://github.com/karpathy/autoresearch. It needs "A single NVIDIA GPU (tested on H100), Python 3.10+, uv" (README, checked 2026-12-12).
- Its README says to start the agent with permissions off. That means the agent runs every command without asking you: only ever do that on a throwaway machine or in a sandbox.
- Forks for other computers, by other people (named in its README): miolini/autoresearch-macos, trevin-creator/autoresearch-mlx (Mac), jsegov/autoresearch-win-rtx (Windows, needs an NVIDIA gaming card), andyluo7/autoresearch (AMD).
- uditgoenka/autoresearch, by Udit Goenka (MIT): a Claude Code skill inspired by autoresearch, for any goal with a number to measure: https://github.com/uditgoenka/autoresearch

Not affiliated with Andrej Karpathy, Udit Goenka, the fork authors named above, Anthropic, NVIDIA, AMD, Apple, Microsoft or GitHub. Andrej Karpathy does not endorse this channel.

Sources (checked 2026-12-12): https://github.com/karpathy/autoresearch (README.md, program.md).
