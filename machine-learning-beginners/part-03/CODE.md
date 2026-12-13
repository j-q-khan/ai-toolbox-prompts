# Full code: Neural Network From Scratch in Python: 50 Lines, Step by Step

Written 2026-12-12 from the docs, not run (docs only); `python -m py_compile` passes. 49 lines, counting comments and blank lines. NumPy only, Python 3.12 or later. The file has no angle brackets. The output below is what the code is written to print; only the first loss and the rounded answers are stated, and "…" marks digits this page can't promise without a run (see "How the output was worked out").

### network_from_scratch.py
```
# network_from_scratch.py: a small neural network learns the XOR puzzle.
# From the video "Neural Network From Scratch in Python: 50 Lines, Step by Step".
# NumPy only. Python 3.12 or later. Install NumPy first with: pip install numpy
import numpy as np

# The either-or puzzle (XOR): the answer is 1 when exactly one input is 1.
inputs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
targets = np.array([[0], [1], [1], [0]])

# A fixed seed, so every run starts from the same random weights.
rng = np.random.default_rng(42)

# The shape: 2 inputs, a hidden layer of 8 neurons, 1 output.
hidden_weights = rng.normal(size=(2, 8))  # random, so each hidden neuron differs
hidden_bias = np.zeros((1, 8))
output_weights = np.zeros((8, 1))  # zero, so every first guess is exactly 0.5
output_bias = np.zeros((1, 1))
learning_rate = 1.0  # the step size


def sigmoid(x):
    """The bend in each neuron: squeezes any number into the range 0 to 1."""
    return 1 / (1 + np.exp(-x))


for round_number in range(20001):
    # Forward pass: the inputs go through the hidden layer to the output.
    hidden = sigmoid(inputs @ hidden_weights + hidden_bias)
    output = sigmoid(hidden @ output_weights + output_bias)

    # Loss: the average of the squared misses. Lower is better.
    loss = np.mean((output - targets) ** 2)
    if round_number % 4000 == 0:
        print(f"round {round_number:5d}:  loss = {loss:.3f}")

    # Backward pass: the blame for each miss, passed from the output
    # back to the hidden layer. A sigmoid's slope at its answer s is s * (1 - s).
    output_blame = (output - targets) * output * (1 - output)
    hidden_blame = (output_blame @ output_weights.T) * hidden * (1 - hidden)

    # Update: turn every weight and bias a small step downhill.
    output_weights -= learning_rate * hidden.T @ output_blame
    output_bias -= learning_rate * output_blame.sum(axis=0, keepdims=True)
    hidden_weights -= learning_rate * inputs.T @ hidden_blame
    hidden_bias -= learning_rate * hidden_blame.sum(axis=0, keepdims=True)

# The result: the network's last guess for each pair, and that guess rounded.
for pair, guess in zip(inputs, output):
    print(f"{pair[0]:.0f} and {pair[1]:.0f}:  guess {guess[0]:.2f},  answer {guess[0]:.0f}")
```

### Example output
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
