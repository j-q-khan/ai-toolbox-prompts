# first_pytorch_model.py: your first PyTorch model learns three kinds of iris

From the video "PyTorch Tutorial for Beginners: Train Your First Model" (Machine Learning for Beginners series, Part 4). Written 2026-12-12.

## What it does
A small PyTorch model learns to tell three kinds of iris flower apart from four measurements (the length and width of the petals and of the sepals, in cm), then is tested on 30 flowers it never trained on.

1. **The data:** the script downloads the Iris dataset (150 flowers, 50 of each kind) from the UCI Machine Learning Repository, turns the measurements and the kinds into **tensors** (PyTorch's tables of numbers), shuffles the flowers with a fixed seed and keeps **30 back for the test**. The model learns from the other 120.
2. **The model:** `nn.Sequential`, three layers in a row: 4 measurements in, a hidden layer of 16 neurons with a ReLU bend (any negative number becomes zero), and 3 scores out, one per kind. The highest score is the guess.
3. **The loss and the optimizer:** cross-entropy loss (how wrong the guesses are) and the Adam optimizer with a learning rate (step size) of 0.01.
4. **The training loop, 200 epochs** (an epoch is one pass over the 120 training flowers): guess, score, clear the old blame (`optimizer.zero_grad()`, because PyTorch adds new gradients on top of old ones), pass the blame back (`loss.backward()`), and step (`optimizer.step()`). It prints the loss every 50 epochs.
5. **The test:** inside `torch.no_grad()` (no gradients kept, so less memory), the model guesses the 30 test flowers, and the script prints how many it got right.

The file is 47 lines, counting comments and blank lines.

## What it needs
- Python 3.12 or later (the series' floor; PyTorch's install page says the latest stable PyTorch needs Python 3.11 or later, and PyTorch 2.15.0's files on PyPI cover Python 3.11 to 3.15, checked 2026-12-12). If you don't have Python yet, see the AI Python series, Part 1: https://youtu.be/pTTZ55tJ1wI
- A terminal: Command Prompt or PowerShell on Windows, Terminal on a Mac.
- PyTorch. These are the lines PyTorch's install page prints (https://pytorch.org/get-started/locally/, Stable 2.15.0, Pip, Python, CPU, checked 2026-12-12):

Windows or Mac:
```
pip3 install torch torchvision
```
Linux:
```
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```
The line also installs torchvision (PyTorch's package for image and video datasets and models). This script doesn't use it; it's there because that's the line the install page gives. If the page shows something different when you open it, use what the page shows.

- The internet, each time you run it: the script downloads the Iris file (about 4 KB) from UCI. No accounts, no keys, and it writes no files.

## How to run it
1. **Save the file.** On this GitHub page, click `first_pytorch_model.py`, then the "Download raw file" button, and move the file into a new, empty folder.
2. **Open a terminal in that folder.** On Windows, open the folder in File Explorer, click the address bar, type `cmd` and press Enter. On a Mac or Linux, open Terminal, type `cd` and a space, drag the folder into the window, and press Return.
3. **Run it.** Type:

- Windows: `py first_pytorch_model.py`
- Mac or Linux: `python3 first_pytorch_model.py`

## Example output
Written from the code, not from a recorded run (the video series is docs only). **Your numbers will differ from this page.** The loss digits are "…" because they can't be worked out without running it, and the last line is an example of the kind of result to expect, not a captured run.

```
epoch  50:  loss = …
epoch 100:  loss = …
epoch 150:  loss = …
epoch 200:  loss = …
test accuracy: 29 of 30 flowers right (97%)
```

What to look for: the loss falls from one line to the next, and the last line says how many of the 30 test flowers the model got right. The script sets a fixed seed (`torch.manual_seed(0)`), so on the same PyTorch it prints the same thing every time you run it.

## Things to try
- **Change the hidden layer.** Change both `16`s in the model line to `4` or `64` and compare the test accuracy.
- **See why the test must stay apart.** Never train on the 30 test flowers: a model can match its training data so closely that it fails on new data (overfitting), and a score on flowers it trained on tells you nothing about new ones. Google's Machine Learning Crash Course explains this: https://developers.google.com/machine-learning/crash-course/overfitting/overfitting

## Data and licence
Iris data: Fisher, R. (1936). Iris [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C56C76. Licensed under Creative Commons Attribution 4.0 International (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/ . The script downloads the file unchanged from https://archive.ics.uci.edu/static/public/53/iris.zip (the Download link on https://archive.ics.uci.edu/dataset/53/iris); it isn't copied into this folder.

Not affiliated with PyTorch, the Linux Foundation, the UCI Machine Learning Repository, Google, Anthropic or anyone named in the video.
