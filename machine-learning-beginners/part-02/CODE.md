# Full code: Neural Networks Explained: Weights, Biases and How a Network Learns

Written 2026-12-12 from the docs, not run (docs only); `python -m py_compile` passes. The output below is what the code is written to print, worked out by hand from the code: there's no randomness, so it's the same on every run. Standard library only. The file has no angle brackets.

### one_neuron.py
```
# one_neuron.py: one artificial neuron learns to turn Celsius into Fahrenheit.
# From the video "Neural Networks Explained: Weights, Biases and How a Network Learns".
# Standard library only. Python 3.12 or later. There is no randomness,
# so every run prints the same thing.

# Three examples, worked out from the real rule (Fahrenheit = Celsius * 1.8 + 32).
# The neuron is never told that rule: it has to find it from the examples.
celsius = [-1.0, 0.0, 1.0]
fahrenheit = [30.2, 32.0, 33.8]

weight = 0.0         # how much the input counts; it starts knowing nothing
bias = 0.0           # the starting nudge added on top
learning_rate = 0.3  # the step size: how far each dial turns in one round

def loss(weight, bias):
    """How wrong the neuron is: the average of the squared misses. Lower is better."""
    return sum((weight * c + bias - f) ** 2 for c, f in zip(celsius, fahrenheit)) / len(celsius)

print(f"start:     weight = {weight:.3f}, bias = {bias:.3f}, loss = {loss(weight, bias):.3f}")

for round_number in range(1, 21):
    # Share out the blame: how much, and which way, each dial added to the misses.
    # (In a network with many layers, backpropagation passes this blame back
    # layer by layer. One neuron has only one step back, so it's worked out here.)
    weight_blame = 0.0
    bias_blame = 0.0
    for c, f in zip(celsius, fahrenheit):
        guess = weight * c + bias   # the neuron: input times weight, plus bias
        miss = guess - f            # how far off this guess is
        weight_blame += 2 * miss * c / len(celsius)
        bias_blame += 2 * miss / len(celsius)

    # Gradient descent: turn each dial one small step against its blame (downhill).
    weight -= learning_rate * weight_blame
    bias -= learning_rate * bias_blame

    if round_number in (1, 2, 3, 5, 10, 20):  # print only a few rounds, to keep it short
        print(f"round {round_number:2d}:  weight = {weight:.3f}, bias = {bias:.3f}, loss = {loss(weight, bias):.3f}")

print(f"Learned rule: Fahrenheit = Celsius * {weight:.3f} + {bias:.3f}")
print(f"100 degrees Celsius is about {weight * 100 + bias:.1f} Fahrenheit")
```

### Example output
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
