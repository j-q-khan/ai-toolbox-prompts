# Build prompt: Fine-Tune an LLM, Part 2

Paste this into Claude Code or another AI assistant that can run commands on your computer. It sets up the files and checks your examples; the training happens in Google Colab, and you run it there yourself. Written from the docs for the video and not run.

---

Use this in Claude Code or any AI assistant that can run commands on my computer. Written from Hugging Face's TRL, PEFT and Datasets docs, Qwen3-0.6B's model card, Google's Colab FAQ and Gemma cookbook, llama.cpp's quantize README and Ollama's Modelfile docs, all checked 2026-12-12. Nothing here was run for the video.

Goal: get the Part 2 fine-tuning files ready on my computer, check my training examples, and tell me exactly what to do in Google Colab and Ollama. Don't train anything on my computer.
Steps, in order:
1. Make a new empty folder called fine-tune-support in my home folder (not inside any existing project), with a data subfolder. Tell me its full path.
2. Put these three files in it, exactly as published at https://github.com/j-q-khan/ai-toolbox-prompts/tree/main/fine-tune-llm/part-02: train_colab.py, data/support_replies.jsonl and Modelfile. If you can't download them, stop and tell me; don't rewrite them from memory.
3. Check data/support_replies.jsonl without changing it: every line must parse as JSON and hold a "messages" list with one "user" message then one "assistant" message. Report the line count and any line that fails. Tell me these 50 examples are invented for the video.
4. If I want my own examples instead, help me write them in the same format: one chat per line, at least 50, questions that really differ from each other, replies in one house style. Refuse to include personal data, real customer messages, passwords or API keys, and remind me that the replies teach a style, not facts that change.
5. Check that the Python file compiles: python -m py_compile train_colab.py. Don't run it.
6. Print the Colab steps for me to do myself: open a new notebook at colab.research.google.com; Runtime > Change runtime type > T4 GPU under Hardware accelerator; upload train_colab.py, and support_replies.jsonl into a folder called data; run !python train_colab.py in a code cell; watch the loss; download support-model-q8_0.gguf when it finishes.
7. Print the Ollama steps: put support-model-q8_0.gguf in the fine-tune-support folder next to the Modelfile, then run ollama create support-bot and ollama run support-bot from that folder. If ollama isn't installed (check read-only with command -v ollama, or Get-Command ollama on Windows), point me to https://ollama.com/download and stop.
Safety: don't install Python packages or models on my computer, don't run train_colab.py here, don't sign in to anything for me, and don't send my files anywhere. The base model is Qwen/Qwen3-0.6B under Apache 2.0.
Output: the folder path, the files and their check results, then the Colab steps and the Ollama steps for me to run.
