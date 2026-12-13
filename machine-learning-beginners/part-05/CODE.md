# Full code: AI Weights Explained: Weights vs Parameters, Open Weights vs Open Source

Written 2026-12-12 from the docs, not run (docs only); `python -m py_compile` passes. 29 lines, counting comments and blank lines. PyTorch plus Python's standard library, Python 3.12 or later. The file has no angle brackets. The output below is what the code is written to print; the counts are exact (worked out by hand below), and the file size is "…" because it can't be known without running it.

### count_parameters.py
```
# count_parameters.py: count a tiny model's weights and biases, then save them to a file.
# From the video "AI Weights Explained: Weights vs Parameters, Open Weights vs Open Source".
# Python 3.12 or later. Install PyTorch first with the command on pytorch.org.
import os

import torch
from torch import nn

# A fixed seed, so the random starting numbers are the same on every run.
torch.manual_seed(0)

# A tiny model: 4 numbers in, a layer of 3 neurons, 2 scores out.
# nn.ReLU() is the bend between the layers; it has no numbers to learn.
model = nn.Sequential(nn.Linear(4, 3), nn.ReLU(), nn.Linear(3, 2))

# Count every weight and every bias, layer by layer.
weights = 0
biases = 0
for name, numbers in model.named_parameters():
    print(f"{name}  {list(numbers.shape)}  {numbers.numel()} numbers")
    if name.endswith("weight"):
        weights += numbers.numel()
    else:
        biases += numbers.numel()
print(f"weights {weights} + biases {biases} = {weights + biases} parameters")

# Save the weights and biases to a file, the way PyTorch's tutorial recommends.
torch.save(model.state_dict(), "tiny_model.pt")
print(f"saved tiny_model.pt: {os.path.getsize('tiny_model.pt')} bytes")
```

### Example output
```
0.weight  [3, 4]  12 numbers
0.bias  [3]  3 numbers
2.weight  [2, 3]  6 numbers
2.bias  [2]  2 numbers
weights 18 + biases 5 = 23 parameters
saved tiny_model.pt: … bytes
```
