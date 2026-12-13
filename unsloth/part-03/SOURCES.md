# Sources: Unsloth Gemma 4: Fine-Tune Gemma 4 on an 8 GB GPU

Part 3 of the Fine-Tune with Unsloth series.

- Unsloth, Gemma 4 Fine-tuning Guide (.md, 2026-12-12): https://unsloth.ai/docs/models/gemma-4/train
- Unsloth's Gemma4_(E2B)-Text notebook (raw, 2026-12-12, LGPL-3.0): https://github.com/unslothai/notebooks/blob/main/nb/Gemma4_(E2B
- Unsloth Studio Colab notebook (raw, 2026-12-12, AGPL-3.0): https://github.com/unslothai/unsloth/blob/main/studio/Unsloth_Studio_Colab.ipynb
- Unsloth, Export (.md, 2026-12-12): https://unsloth.ai/docs/new/studio/export
- Unsloth, Saving to Ollama (.md, 2026-12-12): https://unsloth.ai/docs/basics/inference-and-deployment/saving-to-ollama
- Unsloth, requirements (.md, 2026-12-12): https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements
- Unsloth, Studio start (.md, 2026-12-12): https://unsloth.ai/docs/new/studio/start
- google/gemma-4-E2B-it and -E4B-it (HF API and card, 2026-12-12): https://huggingface.co/google/gemma-4-E2B-it
- Google Colab FAQ (2026-12-12): https://research.google.com/colaboratory/faq.html
- Apache License 2.0 (as quoted in Part 2, 2026-12-12): https://www.apache.org/licenses/LICENSE-2.0
- Ollama docs (raw, 2026-12-12): https://github.com/ollama/ollama/blob/main/docs/modelfile.mdx

## Images

- gemma4-model-select.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2FpZlhqoILYOzznGpbudUk%2Funsloth%20studio%20gemma%20graphic.png?alt=media&token=75e41585-e363-45cf-a87e-4d02960766ed (no licence stated, unsloth.ai/docs by Unsloth AI)
- gemma4-training-progress.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2FeBrnu9zxARIkhOHzd0pq%2FScreenshot%202026-04-07%20at%205.53.32%E2%80%AFAM.png?alt=media&token=dae77231-5020-4e8c-b2b8-cc49a98a9edf (no licence stated, unsloth.ai/docs by Unsloth AI)
- gemma4-loss-unsloth.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2FZZola3h7ujfqz87VdnQm%2FUnsloth%20%2B%20Gemma-4.png?alt=media&token=37fc2b61-ae5b-4203-b9a7-388439aefae5 (no licence stated, unsloth.ai/docs by Unsloth AI)
- gemma4-compare.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2Fvm2CBSg7QBkKwTMKutyr%2FScreenshot%202026-04-07%20at%206.14.50%E2%80%AFAM.png?alt=media&token=8c9c159f-9d5b-4468-8984-681d19ebc427 (no licence stated, unsloth.ai/docs by Unsloth AI)
- gemma4-export.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2FBtpx58zCdrOD4zB4DPSC%2FScreenshot%202026-04-07%20at%206.12.41%E2%80%AFAM.png?alt=media&token=05f05af2-5f7f-4b91-9c99-21d6a9b04935 (no licence stated, unsloth.ai/docs by Unsloth AI)
- studio-colab.png: https://raw.githubusercontent.com/unslothai/unsloth/main/studio/frontend/public/studio%20github%20landscape%20colab%20display.png (AGPL-3.0, unslothai/unsloth by Unsloth AI)
- desktop-train.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2FD7qpbGJLY5YMv0E0QgrB%2Ftrainingrun_LLM-unsloth.gif?alt=media&token=feb766a7-1a7b-4f47-b5f4-b38e3a0d1470 (no licence stated, unsloth.ai/docs by Unsloth AI)
