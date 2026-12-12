# Build prompt: a tiny RAG demo on made-up files (Fine-Tune an LLM, Part 1)

Use this in Claude Code or any AI assistant that can run commands on my computer. Written from Chroma's README (https://github.com/chroma-core/chroma), checked 2026-12-12. Nothing here was run for the video.

Goal: build a tiny RAG (retrieval-augmented generation) demo, so I can see retrieval work before I decide between RAG and fine-tuning. Use only made-up text, in a new folder.
Steps, in order:
1. Make a new empty folder called rag-demo in my home folder (not inside any existing project). Tell me its full path.
2. Inside it, make a Python virtual environment (python -m venv .venv) and install Chroma into it only: pip install chromadb.
3. Write three short made-up text files in rag-demo/docs/, for a made-up bike shop: returns.txt ("This season: returns within 30 days with a receipt."), delivery.txt ("We deliver within 10 miles of the shop, Tuesday to Saturday."), repairs.txt ("A basic tune-up takes two working days."). Mark each file's first line "MADE-UP EXAMPLE".
4. Write rag_demo.py that: creates an in-memory client with chromadb.Client(); creates a collection with client.create_collection("bike-shop"); adds the three files with collection.add(documents=[...], ids=[...]) using the file names as ids; takes a question from the command line; runs collection.query(query_texts=[question], n_results=2); then prints the two closest passages and the augmented prompt it would send to a model: the passages, then "Answer using only the text above:", then the question.
5. Run it once with: python rag_demo.py "Can I still send it back after three weeks?" and show me the output. The returns passage should come first, even though it doesn't contain the words "send it back".
6. Explain in three plain sentences what happened: the files became embeddings, the question was matched by meaning, and the closest passages were added to the prompt. Then say that sending that prompt to a model is the generation step, and that it needs a model of my choice, which this demo leaves out.
Safety: use only the made-up files above. Don't read, index or upload any of my own files, don't ask for or use any API key, and don't install anything outside rag-demo/.venv. The first run downloads Chroma's default embedding model into a cache folder in my home folder (.cache/chroma/onnx_models, per Chroma's code); tell me its full path. When I'm done, I can delete the rag-demo folder and that cache folder to remove everything.
Output: the folder path, the files you made, the command you ran and its output.
