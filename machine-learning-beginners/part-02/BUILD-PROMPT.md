Paste this into Claude Code, the coding assistant from Anthropic, after starting it in a new, empty folder on your computer. It builds one_neuron.py with you one piece at a time, explains each piece in plain words, and runs nothing until you say yes. Written 2026-12-12. Nothing here was run for the video.

Goal: help me build and understand one_neuron.py, a tiny script where one artificial neuron (guess = weight * celsius + bias) learns the Celsius-to-Fahrenheit rule from three examples by gradient descent, using only Python's standard library.
Steps, in order:
1. Check that the current folder is empty. If it isn't, stop and tell me what's in it, and do nothing else.
2. Ask me before running anything. After my yes, check my Python version with python --version (on Windows, py --version). If it's older than 3.12 or missing, stop and point me to https://www.python.org/downloads/ instead of installing anything.
3. Write one_neuron.py in five small pieces, and before each piece explain in plain words what it does and why: the three examples (-1, 0 and 1 degrees Celsius with 30.2, 32 and 33.8 Fahrenheit), and why the neuron is never given the rule; the two dials, weight and bias, both starting at 0.0, and the learning rate of 0.3; the loss, the average of the squared misses; the loop of 20 rounds, which works out each dial's share of the blame (the gradient) and turns each dial one small step against it, printing rounds 1, 2, 3, 5, 10 and 20; and the last two lines, which print the learned rule and the answer for 100 degrees Celsius.
4. While explaining the blame step, tell me that in a network with many layers, backpropagation passes this blame back layer by layer, and that one neuron has only one step back.
5. Use only the standard library: no pip installs, no internet, no other files.
6. Show me the whole file and ask before running it. After my yes, run it once and explain each line of output: how the loss fell, and how the weight and bias settled on 1.8 and 32.
7. Then suggest two changes for me to try myself, one at a time: a learning rate of 2 (the loss grows) and a learning rate of 0.001 (it barely moves), and explain why each happens.
Safety: keep every file inside this folder. No API keys, no accounts, no administrator rights, nothing installed.
Output: one_neuron.py, and a short plain-words explanation after each step.
