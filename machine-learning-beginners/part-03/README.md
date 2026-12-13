# network_from_scratch.py: a small neural network learns the either-or puzzle

From the video "Neural Network From Scratch in Python: 50 Lines, Step by Step" (Machine Learning for Beginners series, Part 3). Written 2026-12-12.

## What it does
A neural network with **two inputs**, a **hidden layer of eight neurons** and **one output** learns the XOR puzzle (the either-or puzzle): the answer is 1 when exactly one of the two inputs is 1, and 0 when they match. One neuron on its own can't learn this, because no single straight line splits the two 1s from the two 0s.

Each round, for 20,000 rounds:
1. **Forward pass:** the network guesses all four pairs. Each neuron multiplies its inputs by its **weights** (how much each input counts), adds a **bias** (a starting nudge) and passes the total through a **sigmoid**, the bend (activation) that squeezes any number into the range 0 to 1.
2. **Loss:** the average of the squared misses. Lower is better. It starts at exactly 0.25, because the output weights start at zero, so every first guess is exactly 0.5.
3. **Backward pass (backpropagation):** the blame for each miss goes to the output first, then is shared out to the hidden neurons through the output weights.
4. **Update (gradient descent):** every weight and bias turns a small step against its blame, times the **learning rate** (1.0 here).

It prints the loss every 4,000 rounds, then each pair's last guess and that guess rounded.

The file is 49 lines, counting comments and blank lines.

## What it needs
- Python 3.12 or later (NumPy 2.5.5, the current version when this was written, needs 3.12 or later). If you don't have Python yet, see the AI Python series, Part 1: https://youtu.be/pTTZ55tJ1wI
- A terminal: Command Prompt or PowerShell on Windows, Terminal on a Mac.
- NumPy. The command NumPy's install page gives (https://numpy.org/install/, checked 2026-12-12) is:

```
pip install numpy
```

No internet after that, no accounts, no keys.

## How to run it
1. **Save the file.** On this GitHub page, click `network_from_scratch.py`, then the "Download raw file" button, and move the file into a new, empty folder.
2. **Open a terminal in that folder.** On Windows, open the folder in File Explorer, click the address bar, type `cmd` and press Enter. On a Mac or Linux, open Terminal, type `cd` and a space, drag the folder into the window, and press Return.
3. **Run it.** Type:

- Windows: `py network_from_scratch.py`
- Mac or Linux: `python3 network_from_scratch.py`

## Example output
Written from the code, not from a recorded run (the video series is docs only). Your numbers will differ a little from this page: only the first loss is worked out exactly here, and "…" marks digits this page can't promise without running it.

```
round     0:  loss = 0.250
round  4000:  loss = …
round  8000:  loss = …
round 12000:  loss = …
round 16000:  loss = …
round 20000:  loss = …
0 and 0:  guess …,  answer 0
0 and 1:  guess …,  answer 1
1 and 0:  guess …,  answer 1
1 and 1:  guess …,  answer 0
```

What to look for: the loss starts at 0.250 and falls toward zero, and the rounded answers come out 0, 1, 1, 0. The guesses are near 0 and 1, never exactly. The script uses a fixed seed (`np.random.default_rng(42)`), so on the same NumPy it prints the same thing every time you run it.

## Things to try
- **See a shape.** Add `print(hidden.shape)` as the last line of the file. It prints `(4, 8)` once: 4 pairs by 8 hidden neurons. Do this before you change the layer sizes, so you know which numbers have to line up (a shape error stops the script before its last line, so the print won't run then) (NumPy's guide for beginners explains `.shape`: https://numpy.org/doc/stable/user/absolute_beginners.html).
- **Change the seed or the hidden layer size** (the `8` in three places: `(2, 8)`, `(1, 8)` and `(8, 1)`) and watch how the loss falls.

## Why the sigmoid matters
Without the sigmoid, every layer is a weighted sum plus a bias, and a weighted sum of weighted sums is still one straight-line rule, however many neurons you add. The best a straight-line rule can do on this puzzle is guess 0.5 for all four pairs, which is a loss of 0.25: where the network started.

## Data and licence
The four pairs are made up for this script from the either-or rule, so no dataset licence applies.

Not affiliated with NumPy, the Python Software Foundation, Google, Andrej Karpathy, Anthropic or anyone named in the video.
