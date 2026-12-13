# one_neuron.py: watch one neuron learn the Celsius-to-Fahrenheit rule

From the video "Neural Networks Explained: Weights, Biases and How a Network Learns" (Machine Learning for Beginners series, Part 2). Written 2026-12-12.

## What it does
One artificial neuron has two dials: a **weight** (how much the input counts) and a **bias** (a starting nudge added on top). Its guess is `weight * celsius + bias`. The script gives it three examples worked out from the real rule (-1, 0 and 1 degrees Celsius are 30.2, 32 and 33.8 Fahrenheit) and never tells it the rule itself.

Each round, for 20 rounds:
1. **Guess:** the neuron guesses Fahrenheit for all three examples.
2. **Measure:** the **loss** is the average of the squared misses. Lower is better.
3. **Share out the blame:** for each dial, it works out which way, and how much, that dial pushed the guesses off. (In a network with many layers this is **backpropagation**, which passes the blame back layer by layer. One neuron has only one step back.)
4. **Step downhill:** each dial turns a small step against its blame. That is **gradient descent**. The size of the step is the **learning rate**, 0.3 here.

It prints a few rounds, the rule it learned, and its answer for 100 degrees Celsius, which it never saw.

## What it needs
- Python 3.12 or later (the series uses 3.12 or later throughout; this script uses only the standard library). If you don't have Python yet, see the AI Python series, Part 1: https://youtu.be/pTTZ55tJ1wI
- A terminal: Command Prompt or PowerShell on Windows, Terminal on a Mac.
- Nothing to install. No internet, no accounts, no keys.

## How to run it
1. **Save the file.** On this GitHub page, click `one_neuron.py`, then the "Download raw file" button, and move the file into a new, empty folder.
2. **Open a terminal in that folder.** On Windows, open the folder in File Explorer, click the address bar, type `cmd` and press Enter. On a Mac or Linux, open Terminal, type `cd` and a space, drag the folder into the window, and press Return.
3. **Run it.** Type:

- Windows: `py one_neuron.py`
- Mac or Linux: `python3 one_neuron.py`

## Example output
Written from the code, not from a recorded run (the video series is docs only). There's no randomness, so the script is written to print exactly this every time:

```
start:     weight = 0.000, bias = 0.000, loss = 1026.160
round  1:  weight = 0.720, bias = 19.200, loss = 164.618
round  2:  weight = 1.152, bias = 26.880, loss = 26.494
round  3:  weight = 1.411, bias = 29.952, loss = 4.295
round  5:  weight = 1.660, bias = 31.672, loss = 0.120
round 10:  weight = 1.789, bias = 31.997, loss = 0.000
round 20:  weight = 1.800, bias = 32.000, loss = 0.000
Learned rule: Fahrenheit = Celsius * 1.800 + 32.000
100 degrees Celsius is about 212.0 Fahrenheit
```

The loss at round 10 isn't exactly zero; it's about 0.00009, which prints as 0.000.

## Things to try
- **A learning rate that's too big.** Change `learning_rate = 0.3` to `learning_rate = 2`. Every step overshoots the bottom and lands further away, so the loss grows. The first three rounds are written to print:

```
round  1:  weight = 4.800, bias = 128.000, loss = 9222.000
round  2:  weight = -3.200, bias = -256.000, loss = 82960.667
round  3:  weight = 10.133, bias = 896.000, loss = 746542.296
```

- **A learning rate that's too small.** Change it to `0.001`. The steps are so tiny that after 20 rounds the bias has only reached about 1.25 (it prints 1.256), when it should be 32.
- **Watch the loss.** If it grows, your learning rate is too big; if it barely moves, it's too small.

## Data and licence
The three examples are worked out from the Celsius-to-Fahrenheit rule for this script, so no dataset licence applies.

Not affiliated with the Python Software Foundation, 3Blue1Brown, Andrej Karpathy, Google, Anthropic or anyone named in the video.
