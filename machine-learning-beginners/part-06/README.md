# embeddings_demo.py: see sentences turned into numbers

From the video "Embeddings Explained: How AI Turns Words Into Numbers" (Machine Learning for Beginners series, Part 6). Written 2026-12-12.

## What it does
It turns six made-up sentences into embeddings, lists of numbers that stand for what each sentence means, and prints the two sentences that mean the most alike.

1. **The sentences:** six short ones, made up for this video. Only two of them, about a cat on a sofa and a kitten on a couch, mean nearly the same thing, and they share almost no words.
2. **The model:** `all-MiniLM-L6-v2`, a small free model (about 22.7 million learned numbers, Apache 2.0 licence, from its model card). The first run downloads it from Hugging Face; later runs use the saved copy.
3. **The embeddings:** `model.encode(sentences)` gives each sentence a list of 384 numbers, called a vector, and the script prints the shape, `(6, 384)`: 6 sentences, 384 numbers each.
4. **The scores:** `model.similarity(embeddings, embeddings)` scores every sentence against every other one; higher means nearer in meaning (the library uses cosine similarity unless you set another). The script takes each pair once and prints the top one.

The file is 35 lines, counting comments and blank lines.

## What it needs
- Python 3.12 or later (the series' floor; the library's docs recommend Python 3.10 or later, checked 2026-12-12). If you don't have Python yet, see the AI Python series, Part 1: https://youtu.be/pTTZ55tJ1wI
- A terminal: Command Prompt or PowerShell on Windows, Terminal on a Mac.
- The sentence-transformers library. This is the line its installation page, its GitHub README and the model card print (https://sbert.net/docs/installation.html, version 6.3.0 on PyPI, checked 2026-12-12):

```
pip install -U sentence-transformers
```
It also installs what the library needs, including PyTorch (PyPI lists torch 2.2 or later among its requirements). If the page shows something different when you open it, use what the page shows.

- **An internet connection on the first run**, to download the model from Hugging Face. No account or key is needed. The library keeps the model in its own cache folder, so later runs don't download it again. The script itself writes no files.

## How to run it
1. **Save the file.** On this GitHub page, click `embeddings_demo.py`, then the "Download raw file" button, and move the file into a new, empty folder.
2. **Open a terminal in that folder.** On Windows, open the folder in File Explorer, click the address bar, type `cmd` and press Enter. On a Mac or Linux, open Terminal, type `cd` and a space, drag the folder into the window, and press Return.
3. **Run it.** Type:

- Windows: `py embeddings_demo.py`
- Mac or Linux: `python3 embeddings_demo.py`

## Example output
Written from the code, not from a recorded run (the video series is docs only). The shape `(6, 384)` is exact: the model card says the model gives 384 numbers per sentence. The pair is the one the script is expected to pick, since it's the only two sentences about the same thing. The score is "0.…" because it can't be known without running it; your run prints the real number, to four decimal places.

```
Each sentence is now a list of numbers: (6, 384)
Nearest in meaning (score 0.…):
  My cat is asleep on the sofa.
  A kitten is napping on the couch.
```
On the first run, you'll also see the library's download messages before these lines.

## Things to try
- **Add a sentence.** Add a seventh sentence that means the same as one of the others in different words (for example, about the snow), guess which pair will win, then run it and compare.
- **Search by meaning.** The library's docs show a ready-made `semantic_search()` function that finds the top matches for a question among many texts: https://sbert.net/examples/sentence_transformer/applications/semantic-search/README.html
- **Keep texts short.** The model card says: "By default, input text longer than 256 word pieces is truncated."
- **Don't mix models.** Only compare vectors made by the same model. If you switch models, turn every text into vectors again with the new one.

## Learn more
- Sentence Transformers documentation: https://sbert.net/
- The all-MiniLM-L6-v2 model card: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Google's Machine Learning Crash Course, Embeddings: https://developers.google.com/machine-learning/crash-course/embeddings

## Licence
No dataset is used: the six sentences are made up. The model, all-MiniLM-L6-v2, carries the Apache 2.0 licence on its model card (licence tag `apache-2.0`, checked 2026-12-12). Not affiliated with Hugging Face, the Sentence Transformers project, Google, PyTorch, Anthropic or anyone named in the video.
