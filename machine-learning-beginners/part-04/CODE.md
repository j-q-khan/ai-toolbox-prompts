# Full code: PyTorch Tutorial for Beginners: Train Your First Model

Written 2026-12-12 from the docs, not run (docs only); `python -m py_compile` passes. 47 lines, counting comments and blank lines. PyTorch plus Python's standard library, Python 3.12 or later. The file has no angle brackets. The output below is what the code is written to print; the loss digits are "…" because they can't be worked out by hand, and the accuracy line is an example value, not a captured run (see "How the output was worked out").

### first_pytorch_model.py
```
# first_pytorch_model.py: a small PyTorch model learns three kinds of iris flower.
# From the video "PyTorch Tutorial for Beginners: Train Your First Model".
# Python 3.12 or later. Install PyTorch first with the command on pytorch.org.
# Iris data: Fisher, R. (1936). Iris [Dataset]. UCI Machine Learning Repository.
# https://doi.org/10.24432/C56C76 (CC BY 4.0). The script downloads it each run.
import io
import urllib.request
import zipfile

import torch
from torch import nn

# The data: 150 flowers, 4 measurements each (in cm), and the kind of iris.
URL = "https://archive.ics.uci.edu/static/public/53/iris.zip"
raw = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(URL).read())).read("iris.data")
rows = [line.split(",") for line in raw.decode().splitlines() if line]
kinds = sorted({row[4] for row in rows})  # the three kinds of iris
measurements = torch.tensor([[float(x) for x in row[:4]] for row in rows])
labels = torch.tensor([kinds.index(row[4]) for row in rows])

# Shuffle with a fixed seed, then keep 30 flowers back for the test.
torch.manual_seed(0)
order = torch.randperm(len(rows))
train, test = order[:120], order[120:]

# The model: 4 measurements in, 16 hidden neurons, 3 scores out.
model = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 3))

# The loss and the optimizer.
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

# The training loop, 200 epochs: guess, score, clear the old blame, blame, step.
for epoch in range(1, 201):
    guesses = model(measurements[train])
    loss = loss_fn(guesses, labels[train])
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    if epoch % 50 == 0:
        print(f"epoch {epoch:3d}:  loss = {loss.item():.3f}")

# The test: 30 flowers the model never trained on.
with torch.no_grad():
    predicted = model(measurements[test]).argmax(dim=1)
correct = (predicted == labels[test]).sum().item()
print(f"test accuracy: {correct} of {len(test)} flowers right ({correct / len(test):.0%})")
```

### Example output
```
epoch  50:  loss = …
epoch 100:  loss = …
epoch 150:  loss = …
epoch 200:  loss = …
test accuracy: 29 of 30 flowers right (97%)
```
