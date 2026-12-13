Paste this into Claude Code, the coding assistant from Anthropic, after starting it in a new, empty folder on your computer. It builds count_parameters.py with you one piece at a time, explains each piece in plain words, and runs nothing until you say yes. Written 2026-12-12. Nothing here was run for the video.

Goal: help me build and understand count_parameters.py, a short PyTorch script that builds a tiny model (4 inputs, a layer of 3 neurons with ReLU, 2 outputs), counts its weights and biases layer by layer, and saves them to a file, so I can see that a model's weights are numbers in a file.
Steps, in order:
1. Check that the current folder is empty. If it isn't, stop and tell me what's in it, and do nothing else.
2. Ask me before running anything. After my yes, check my Python version with python --version (on Windows, py --version). If it's older than 3.12 or missing, stop and point me to https://www.python.org/downloads/ instead of installing it.
3. Ask before installing PyTorch. After my yes, install it with the line https://pytorch.org/get-started/locally/ gives for my system with Stable, Pip, Python and CPU chosen (on 2026-12-12 that was pip3 install torch torchvision on Windows and Mac, and pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cpu on Linux), and nothing else.
4. Write count_parameters.py in three small pieces, and before each piece explain in plain words what it does and why: set torch.manual_seed(0) and build the model, nn.Sequential(nn.Linear(4, 3), nn.ReLU(), nn.Linear(3, 2)), saying what a weight and a bias are and why ReLU has none; loop over model.named_parameters(), print each name, its shape and its count (numel), add the weights and the biases up separately and print the total; then save model.state_dict() to tiny_model.pt with torch.save and print the file's size in bytes.
5. Before running it, work out the counts with me by hand: 4 × 3 weights + 3 biases, then 3 × 2 weights + 2 biases, 23 in all, and explain why the names jump from 0 to 2.
6. Keep the whole file under 40 lines: PyTorch and Python's standard library only, no other installs, and the only file written is tiny_model.pt in this folder.
7. Show me the whole file and ask before running it. After my yes, run it once and check the printed counts against our hand count.
8. Then suggest one thing for me to try myself: change the 3 hidden neurons to 8, work out the new total by hand first, then run it and compare.
Safety: keep every file inside this folder. No API keys, no accounts, no administrator rights, no other downloads: the only install is PyTorch, and only after I say yes.
Output: count_parameters.py, and a short plain-words explanation after each step.
