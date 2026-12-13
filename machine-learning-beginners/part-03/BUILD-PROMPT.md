Paste this into Claude Code, the coding assistant from Anthropic, after starting it in a new, empty folder on your computer. It builds network_from_scratch.py with you one piece at a time, explains each piece in plain words, and runs nothing until you say yes. Written 2026-12-12. Nothing here was run for the video.

Goal: help me build and understand network_from_scratch.py, a small neural network written with NumPy only (two inputs, a hidden layer of eight sigmoid neurons, one sigmoid output) that learns the XOR puzzle from its four pairs by backpropagation and gradient descent.
Steps, in order:
1. Check that the current folder is empty. If it isn't, stop and tell me what's in it, and do nothing else.
2. Ask me before running anything. After my yes, check my Python version with python --version (on Windows, py --version). If it's older than 3.12 or missing, stop and point me to https://www.python.org/downloads/ instead of installing it.
3. Ask before installing NumPy. After my yes, install it with the command NumPy's install page gives, pip install numpy, and nothing else.
4. Write network_from_scratch.py in six small pieces, and before each piece explain in plain words what it does and why: the four XOR pairs (inputs) and their right answers (targets); a seeded random generator, np.random.default_rng(42), and why a seed makes every run start the same; the weights and biases (hidden weights random, hidden biases zero, output weights and bias zero, so every first guess is exactly 0.5) and the learning rate of 1.0; the sigmoid, and why the network can't learn XOR without it; the loop of 20,000 rounds with the forward pass, the loss (the average of the squared misses, printed every 4,000 rounds), the backward pass (the output's blame, then the hidden layer's share of it) and the update; and the last lines, which print each pair's guess and that guess rounded.
5. Keep the whole file under 60 lines, NumPy only: no other installs, no internet, no other files.
6. Show me the whole file and ask before running it. After my yes, run it once and explain the output: how the loss fell from 0.250, and whether the four rounded answers came out 0, 1, 1, 0.
7. Then suggest one thing for me to try myself: add print(hidden.shape) as the file's last line, so it prints one shape, and explain what (4, 8) means.
Safety: keep every file inside this folder. No API keys, no accounts, no administrator rights; the only install is NumPy, and only after I say yes.
Output: network_from_scratch.py, and a short plain-words explanation after each step.
