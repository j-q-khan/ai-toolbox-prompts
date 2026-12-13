# embeddings_demo.py: turn six sentences into numbers and find the two that mean the most alike.
# From the video "Embeddings Explained: How AI Turns Words Into Numbers".
# Python 3.12 or later. Install first: pip install -U sentence-transformers
from sentence_transformers import SentenceTransformer

# Six made-up sentences. Only two of them mean nearly the same thing.
sentences = [
    "My cat is asleep on the sofa.",
    "The bus to town leaves at nine.",
    "Add a pinch of salt to the soup.",
    "A kitten is napping on the couch.",
    "Our printer has run out of ink.",
    "It is going to snow tonight.",
]

# The first run downloads the model from Hugging Face; later runs use the saved copy.
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# Turn every sentence into a list of numbers (an embedding, or vector).
embeddings = model.encode(sentences)
print("Each sentence is now a list of numbers:", embeddings.shape)

# Score every sentence against every other one: higher means nearer in meaning.
scores = model.similarity(embeddings, embeddings)

# List every pair once (skipping each sentence against itself), then keep the top score.
pairs = []
for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):
        pairs.append((float(scores[i][j]), i, j))
best_score, i, j = max(pairs)

print(f"Nearest in meaning (score {best_score:.4f}):")
print("  " + sentences[i])
print("  " + sentences[j])
