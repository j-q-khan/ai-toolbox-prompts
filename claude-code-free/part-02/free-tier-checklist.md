# Free LLM API tiers: checklist (facts checked 2026-12-05)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Before you use any free tier
- [ ] One account per company. Never share a key or a link with anyone.
- [ ] A fresh key for each test; delete it when you're done.
- [ ] Dummy code and made-up data only: no passwords, keys or private files.
- [ ] Read the company's own terms. A tool that pools keys doesn't change them.

## Limits and catches
- [ ] Google Gemini API: free plan "Content used to improve our products"; the paid plan's are not.
- [ ] OpenRouter: :free models, 50 requests a day (1,000 after buying at least 10 credits). "Fallbacks to paid models are billed": for a backup, use openrouter/free, which "falls back only to other free models".
- [ ] Groq: a Free tier; the public rate-limit table is the Developer plan. Check your account's limits page.
- [ ] Cerebras: $5 in free credits after adding a verified payment method; they expire 30 days after they're granted.
- [ ] NVIDIA NIM: free access for prototyping, research, development and testing only. Production needs an NVIDIA AI Enterprise license.

## Privacy (checked 2026-12-05)
- [ ] Google: free-plan prompts used to improve its products.
- [ ] OpenRouter: "does not use your Inputs or Outputs for model training"; some providers may; separate account settings for paid and free models.
- [ ] Cerebras: "We do not retain inputs and outputs associated with our training, inference and chatbot Services." (policy effective Aug 27, 2024)
- [ ] Groq: its privacy policy points to its services agreement for API data; training not stated there.
- [ ] NVIDIA NIM: not stated on the NIM docs page.

## Claude Code
- [ ] Anthropic "doesn't support routing Claude Code to non-Claude models through any gateway". On a pooled free router, the Claude names are only labels: a free model writes the answer.

Sources: aistudio.google.com/docs/pricing ; openrouter.ai/docs/api/reference/limits ; openrouter.ai/docs/guides/routing/model-variants/free ; openrouter.ai/privacy ; console.groq.com/docs/rate-limits ; console.groq.com/docs/billing-faqs ; inference-docs.cerebras.ai/support/rate-limits ; cerebras.ai/privacy-policy ; docs.api.nvidia.com/nim/docs/product ; github.com/tashfeenahmed/freellmapi
