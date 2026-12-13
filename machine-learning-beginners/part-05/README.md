# count_parameters.py: see a model's weights as numbers in a file

From the video "AI Weights Explained: Weights vs Parameters, Open Weights vs Open Source" (Machine Learning for Beginners series, Part 5). Written 2026-12-12.

## What it does
It builds a tiny PyTorch model, counts every number the model has to learn, and saves those numbers to a file.

1. **The model:** `nn.Sequential`, three parts in a row: 4 numbers in, a layer of 3 neurons with a ReLU bend (any negative number becomes zero), and 2 scores out. It's never trained, so its numbers are random starting values (fixed by `torch.manual_seed(0)`, so they're the same every run).
2. **The count:** for each layer it prints the name, the shape and how many numbers it holds, then adds up the **weights** (how much each input counts) and the **biases** (a starting nudge for each neuron). Weights and biases together are the model's **parameters**.
3. **The file:** it saves the weights and biases with `torch.save(model.state_dict(), "tiny_model.pt")`, the way PyTorch's Saving and Loading Models tutorial recommends, and prints the file's size in bytes.

The file is 29 lines, counting comments and blank lines.

## What it needs
- Python 3.12 or later (the series' floor; PyTorch's install page says the latest stable PyTorch needs Python 3.11 or later, checked 2026-12-12). If you don't have Python yet, see the AI Python series, Part 1: https://youtu.be/pTTZ55tJ1wI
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

- No internet, accounts or keys. **It writes one file, `tiny_model.pt`, in the folder you run it from.** Delete it whenever you like.

## How to run it
1. **Save the file.** On this GitHub page, click `count_parameters.py`, then the "Download raw file" button, and move the file into a new, empty folder.
2. **Open a terminal in that folder.** On Windows, open the folder in File Explorer, click the address bar, type `cmd` and press Enter. On a Mac or Linux, open Terminal, type `cd` and a space, drag the folder into the window, and press Return.
3. **Run it.** Type:

- Windows: `py count_parameters.py`
- Mac or Linux: `python3 count_parameters.py`

## Example output
Written from the code, not from a recorded run (the video series is docs only). The counts are exact: they're worked out by hand below and don't depend on the random values. The file size is "…" because the exact number of bytes can't be known without running it; your run prints a real number there.

```
0.weight  [3, 4]  12 numbers
0.bias  [3]  3 numbers
2.weight  [2, 3]  6 numbers
2.bias  [2]  2 numbers
weights 18 + biases 5 = 23 parameters
saved tiny_model.pt: … bytes
```

## The count, by hand
- `0` and `2` are the two layers' places in the model. Place `1` is the ReLU bend, which has no numbers to learn, so it isn't listed.
- **Layer 0, `nn.Linear(4, 3)`:** each of the 4 inputs reaches each of the 3 neurons through its own weight, so the weight has the shape [3, 4]: 3 × 4 = **12 weights**. Each neuron has one bias: **3 biases**.
- **Layer 2, `nn.Linear(3, 2)`:** weight [2, 3]: 2 × 3 = **6 weights**, and **2 biases**.
- **Total:** weights 12 + 6 = 18, biases 3 + 2 = 5, parameters 18 + 5 = **23**.

A model sold as "8 billion parameters" is the same idea: 8 billion numbers like these, learned in training and saved in files.

## Things to try
- **Change the layer.** Change both `3`s in the model line to `8`, work out the new total by hand first (4 × 8 + 8, then 8 × 2 + 2), then run it and compare.
- **Check a real model's licence.** On Hugging Face, a model's licence sits in the metadata at the top of its model card (the README.md file), often with a link to the full text. Hugging Face's docs: "Remember to seek out and respect a project's license if you're considering using their code or data." https://huggingface.co/docs/hub/repositories-licenses

## Learn more
- The Open Source AI Definition 1.0 (Open Source Initiative): https://opensource.org/ai/open-source-ai-definition
- "Open Weights: not quite what you've been told" (Open Source Initiative): https://opensource.org/ai/open-weights
- PyTorch tutorial, Saving and Loading Models: https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html

## Licence
No dataset is used. Not affiliated with the Open Source Initiative, Hugging Face, DeepSeek, Meta, PyTorch, the Linux Foundation, Anthropic or anyone named in the video.
