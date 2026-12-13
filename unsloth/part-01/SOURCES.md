# Sources: Unsloth Tutorial: Fine-Tune Your First AI Model With No Code

Part 1 of the Fine-Tune with Unsloth series.

- Unsloth, get started (2026-12-12): https://unsloth.ai/docs/new/studio/start
- Unsloth Desktop (2026-12-12): https://unsloth.ai/docs/desktop
- Unsloth Studio (2026-12-12): https://unsloth.ai/docs/new/studio
- Unsloth README and LICENSE (2026-12-12): https://github.com/unslothai/unsloth
- Unsloth requirements (2026-12-12): https://unsloth.ai/docs/get-started/fine-tuning-for-beginners/unsloth-requirements
- Unsloth Qwen3.5 fine-tuning guide (2026-12-12): https://unsloth.ai/docs/models/qwen3.5/fine-tune
- Qwen3.5-2B and -4B (Hugging Face API, 2026-12-12): https://huggingface.co/Qwen/Qwen3.5-2B
- Unsloth fine-tuning guide (2026-12-12): https://unsloth.ai/docs/get-started/fine-tuning-llms-guide
- Unsloth hyperparameters guide (2026-12-12): https://unsloth.ai/docs/get-started/fine-tuning-llms-guide/lora-hyperparameters-guide
- Unsloth datasets guide (2026-12-12): https://unsloth.ai/docs/get-started/fine-tuning-llms-guide/datasets-guide
- Unsloth export (2026-12-12): https://unsloth.ai/docs/new/studio/export
- Unsloth troubleshooting (2026-12-12): https://unsloth.ai/docs/basics/troubleshooting-and-faqs
- Unsloth Data Recipes (2026-12-12): https://unsloth.ai/docs/new/studio/data-recipe
- LM Studio docs, prompt template (critic, 2026-12-12): https://lmstudio.ai/docs/app/advanced/prompt-template
- Google Colab FAQ (2026-12-12): https://research.google.com/colaboratory/faq.html

## Images

- desktop-chat.png: https://raw.githubusercontent.com/unslothai/unsloth/main/images/unsloth-desktop-qwen4.png (Apache-2.0, unslothai/unsloth by Unsloth AI)
- train-configure.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2FxV1PO5DbF3ksB51nE2Tw%2Fmore%20cropped%20ui%20for%20homepage.png?alt=media&token=f75942c9-3d8d-4b59-8ba2-1a4a38de1b86 (no licence stated, unsloth.ai/docs by Unsloth AI)
- training-progress.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2Fah3G1rYgRaDNY8Ay6Uw7%2Fimage.png?alt=media&token=0528c15e-7a4b-4028-8070-95dc0871da5d (no licence stated, unsloth.ai/docs by Unsloth AI)
- compare-mode.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2Fvm2CBSg7QBkKwTMKutyr%2FScreenshot%202026-04-07%20at%206.14.50%E2%80%AFAM.png?alt=media&token=8c9c159f-9d5b-4468-8984-681d19ebc427 (no licence stated, unsloth.ai/docs by Unsloth AI)
- export-configuration.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2FzB12XFNP3UjoAT1l9vz3%2Fimage.png?alt=media&token=021b8864-b2c5-4a92-927e-e23350610036 (no licence stated, unsloth.ai/docs by Unsloth AI)
- export-method.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2Fh4sPts9rJhHiGqf0UxIs%2Fimage.png?alt=media&token=4f1d6a76-bd40-4471-ab8d-0b2fe33d0410 (no licence stated, unsloth.ai/docs by Unsloth AI)
- export-save.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2FfsBaE8V2o69jSyCVGIz4%2Fimage.png?alt=media&token=4ef3fa06-d25b-424a-91e3-42debd3b6908 (no licence stated, unsloth.ai/docs by Unsloth AI)
- data-recipes.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2Fcc9T0V8WsyjcuOE2sIVV%2Fdata%20recipes%20longer.png?alt=media&token=5ae33e8d-09b1-45e0-8f5c-40dca8bbcf0c (no licence stated, unsloth.ai/docs by Unsloth AI)
- studio-colab.png: https://raw.githubusercontent.com/unslothai/unsloth/main/studio/frontend/public/studio%20github%20landscape%20colab%20display.png (AGPL-3.0, unslothai/unsloth by Unsloth AI)
- desktop-train.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2FD7qpbGJLY5YMv0E0QgrB%2Ftrainingrun_LLM-unsloth.gif?alt=media&token=feb766a7-1a7b-4f47-b5f4-b38e3a0d1470 (no licence stated, unsloth.ai/docs by Unsloth AI)
- select-model-finetuned-tab.png: https://3215535692-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FxhOjnexMCB3dmuQFQ2Zq%2Fuploads%2FxZs1wCOyXbAeKVCjSMff%2Fimage.png?alt=media&token=49812361-d723-4286-93c6-7df6989c33c5 (no licence stated, unsloth.ai/docs by Unsloth AI)
