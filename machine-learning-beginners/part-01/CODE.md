# Full code: Machine Learning Explained for Beginners: AI vs Machine Learning vs Deep Learning

Written 2026-12-12 from the docs, not run (docs only); `python -m py_compile` passes. The output below is what the code is written to print, worked out by hand from the code: there's no randomness, so it's the same on every run. Standard library only.

### fit_line.py
```
# fit_line.py: a computer finds a pattern from examples, by trial and correction.
# From the video "Machine Learning Explained for Beginners: AI vs Machine Learning vs Deep Learning".
# Standard library only. Python 3.12 or later. The data is made up. There is no randomness,
# so every run prints the same thing.

xs = [1, 2, 3, 4]   # the inputs
ys = [3, 5, 7, 9]   # the right answers (made up: double it, add one)

def error(w, b):
    """How wrong the line y = w * x + b is: the average of the squared misses."""
    return sum((y - (w * x + b)) ** 2 for x, y in zip(xs, ys)) / len(xs)

w, b = 0.0, 0.0     # the first guess: w is how steep the line is, b is how high it starts
step = 0.5          # how far each nudge moves w or b

print(f"start:   w = {w:.1f}, b = {b:.1f}, error = {error(w, b):.3f}")
for round_number in range(1, 101):
    # Try four small nudges and keep whichever makes the error smallest.
    tries = [(w + step, b), (w - step, b), (w, b + step), (w, b - step)]
    best = min([(w, b)] + tries, key=lambda guess: error(*guess))  # a tie keeps the current guess
    if best == (w, b):
        print("No nudge makes the error smaller, so training stops.")
        break
    w, b = best
    print(f"round {round_number}: w = {w:.1f}, b = {b:.1f}, error = {error(w, b):.3f}")

print(f"The line it found: y = {w:.1f} * x + {b:.1f}")
print(f"Prediction for an input of 10: {w * 10 + b:.1f}")
```

### Example output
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
