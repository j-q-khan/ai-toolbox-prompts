# fit_line.py: watch a computer learn a line from four examples

From the video "Machine Learning Explained for Beginners: AI vs Machine Learning vs Deep Learning" (Machine Learning for Beginners series, Part 1). Written 2026-12-12.

## What it does
It is the smallest training loop we could write. The script is given four made-up examples (inputs 1, 2, 3, 4 with answers 3, 5, 7, 9) and has to find the straight line `y = w * x + b` that fits them, without being told the rule.

1. **Guess:** it starts with `w = 0` and `b = 0`, a flat line at zero.
2. **Measure:** it works out the error, the average of the squared misses. Lower is better; zero means every answer is right.
3. **Adjust:** each round it tries four nudges (w up, w down, b up, b down, each by 0.5) and keeps whichever makes the error smallest.
4. **Repeat:** until no nudge makes the error smaller.

It then prints the line it found and a prediction for an input it never saw (10).

## What it needs
- Python 3.12 or later (the series uses 3.12 or later throughout; this script uses only the standard library). If you don't have Python yet, see the AI Python series, Part 1: https://youtu.be/pTTZ55tJ1wI
- A terminal: Command Prompt or PowerShell on Windows, Terminal on a Mac.
- Nothing to install. No internet, no accounts, no keys.

## How to run it
1. **Save the file.** On this GitHub page, click `fit_line.py`, then the "Download raw file" button, and move the file into a new, empty folder.
2. **Open a terminal in that folder.** On Windows, open the folder in File Explorer, click the address bar, type `cmd` and press Enter. On a Mac or Linux, open Terminal, type `cd` and a space, drag the folder into the window, and press Return.
3. **Run it.** Type:

- Windows: `py fit_line.py`
- Mac or Linux: `python3 fit_line.py`

## Example output
Written from the code, not from a recorded run (the video series is docs only). The data has no randomness, so the script is written to print exactly this every time:

```
start:   w = 0.0, b = 0.0, error = 41.000
round 1: w = 0.5, b = 0.0, error = 25.375
round 2: w = 1.0, b = 0.0, error = 13.500
round 3: w = 1.5, b = 0.0, error = 5.375
round 4: w = 2.0, b = 0.0, error = 1.000
round 5: w = 2.0, b = 0.5, error = 0.250
round 6: w = 2.0, b = 1.0, error = 0.000
No nudge makes the error smaller, so training stops.
The line it found: y = 2.0 * x + 1.0
Prediction for an input of 10: 21.0
```

## Things to try
- **Ask about a much bigger input.** Change the last line's `10` to `1000` (both places). It will say 2001.0, with no doubt at all, because the pattern is all it has.
- **Add a point that doesn't fit.** Add a fifth input and answer that break the rule, for example `xs = [1, 2, 3, 4, 5]` and `ys = [3, 5, 7, 9, 20]`. No straight line passes through all five, so the error stops above zero. That is what real, untidy data is like.

## Data and licence
The four examples are made up for this script, so no dataset licence applies.

Not affiliated with the Python Software Foundation, Google, the PyTorch project, Anthropic or anyone named in the video.
