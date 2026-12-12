# Full code: Autoresearch Explained: Karpathy's AI Agent That Runs Training Experiments Overnight

This video's file, our own toy, written for this video (2026-12-12), not run. It holds no autoresearch code. Also in `guide/karpathy-github/part-02/` with its README.md.

### keep_or_discard.py
```
"""keep_or_discard.py: a TOY, not autoresearch.

Our own illustration (The AI Toolbox, Karpathy for Beginners, Part 2) of the idea behind
Andrej Karpathy's autoresearch: try one change, score it, keep it only if the score went down,
otherwise throw it away, and repeat. Here the "model" is one number and the "training run" is a
made-up score, so it finishes in a moment on any computer. No autoresearch code, no GPU, no key,
no network: Python 3.8+ standard library only.
Usage: python keep_or_discard.py [tries] [seed]      (defaults: 20 tries, seed 42)
Written 2026-12-12; not run for the video.
"""
import random
import sys

HIDDEN_BEST = 3.7  # the loop never looks at this; it only sees the score


def score(value):
    """Lower is better, like autoresearch's val_bpb. A made-up stand-in for a 5-minute training run."""
    return (value - HIDDEN_BEST) ** 2 + 1.0


def main():
    try:
        tries = int(sys.argv[1]) if len(sys.argv) > 1 else 20
        seed = int(sys.argv[2]) if len(sys.argv) > 2 else 42
    except ValueError:
        sys.exit("Usage: python keep_or_discard.py [tries] [seed]   (both whole numbers)")
    if tries < 1:
        sys.exit("tries must be 1 or more.")
    rng = random.Random(seed)  # same seed, same run
    best_value = 0.0
    best = score(best_value)
    kept = 0
    print("try\tvalue\tscore\tstatus\tdescription")  # columns modelled on program.md's results.tsv
    print(f"0\t{best_value:.3f}\t{best:.6f}\tkeep\tbaseline")
    for n in range(1, tries + 1):
        change = rng.uniform(-1.0, 1.0)  # the "experiment": nudge the number
        value = best_value + change
        s = score(value)
        if s < best:  # better: keep it (autoresearch "advances the branch")
            best_value, best, status = value, s, "keep"
            kept += 1
        else:  # equal or worse: throw it away (autoresearch does a git reset)
            status = "discard"
        print(f"{n}\t{value:.3f}\t{s:.6f}\t{status}\tchange the value by {change:+.3f}")
    print(f"\n{tries} tries, {kept} kept. Best value {best_value:.3f}, best score {best:.6f} (lower is better).")


if __name__ == "__main__":
    main()
```
