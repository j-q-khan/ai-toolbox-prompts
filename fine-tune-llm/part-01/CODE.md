# Full code: Fine Tuning vs RAG: Which One Does Your AI Project Need?

This video's files, written from Microsoft's, OpenAI's and Anthropic's docs and the tools' READMEs (checked 2026-12-12), not run. Also in `guide/fine-tune-llm-github/part-01/`.

### 1. decide.md
```
# Fine-tuning or RAG? Decide in three questions (from the docs, checked 2026-12-12)

Part 1 of the Fine-Tune an LLM series. Every quote below is from the maker's own page, checked on 12 December 2026. The bike shop and the ticket examples are made up.

To keep a copy: paste it into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Step 1: write down one wrong answer

- [ ] Write down one question your AI gets wrong, and the answer you wanted.
- [ ] Is it a wrong **fact** (an old price, a policy it doesn't know) or a wrong **shape** (the wrong format, tone or length)?

## The three questions

- [ ] **1. Have you tried a better prompt?** Clear instructions, plus a few examples of the answer you want, right in the prompt. OpenAI: "The prompt engineering process may be all you need in order to get great results for your use case." (https://platform.openai.com/docs/guides/model-optimization)
  - If that fixes it, stop here. No search index, no training.
- [ ] **2. Does the answer depend on your documents, or on facts that change?** Use **RAG** (retrieval-augmented generation): the model looks things up in your documents before it answers. Microsoft: "Use RAG when you need answers grounded in private or frequently changing data." (https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/retrieval-augmented-generation)
- [ ] **3. Is the problem a format, a tone, or one narrow task done the same way every time?** **Fine-tune**: more training on your own examples, so the model's habits change. Microsoft: "Use fine-tuning when you need to change model behavior, style, or task performance, rather than add fresh knowledge." (same page)
- [ ] Yes to both 2 and 3? Use both: fine-tune for the habit, RAG for the facts.

## Before you build either

- [ ] Keep a few test questions with the answers you expect, and check them before and after every change. OpenAI: "Use representative inputs to measure quality, then improve the prompt and test it again."

## One-page comparison

| | RAG | Fine-tuning |
|---|---|---|
| What it changes | The facts the model sees at question time | The model's weights: its trained-in habits |
| Good for | Documents, prices, policies that change; private data | A fixed format, a tone, one narrow task done the same way |
| What you need | Your documents, a search index (often a vector database) | Good examples: inputs paired with the answers you want; a GPU for training |
| When facts change | Swap the document. Nothing is retrained | Train again. Until then it repeats the old facts |
| Costs (Microsoft's docs) | "Retrieval costs and latency", "Embedding costs and latency", "Token usage: Retrieved passages increase input tokens, which can increase cost." | "Training adds training and hosting costs and doesn't replace retrieval for current information" |
| Open-source tools | AnythingLLM, Chroma, LlamaIndex, LangChain | Hugging Face TRL, Axolotl, Unsloth |

## The mistake to avoid

Fine-tuning a model on prices, stock or policies that change. The model keeps quoting the old ones until you train it again. Put changing facts in documents and use RAG.

## Made-up example: a bike shop

- RAG job: the help desk bot must quote this season's returns policy ("This season: returns within 30 days with a receipt.").
- Fine-tuning job: every support email must become a ticket in exactly this shape:

~~~
{"category": "returns", "priority": "normal", "summary": "Customer wants to return an item"}
~~~

Sources (checked 2026-12-12): https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/retrieval-augmented-generation ; https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/fine-tuning-considerations ; https://platform.openai.com/docs/guides/model-optimization ; https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview ; https://github.com/Mintplex-Labs/anything-llm ; https://github.com/chroma-core/chroma ; https://github.com/run-llama/llama_index ; https://github.com/langchain-ai/langchain ; https://github.com/huggingface/trl ; https://github.com/axolotl-ai-cloud/axolotl ; https://github.com/unslothai/unsloth
```
