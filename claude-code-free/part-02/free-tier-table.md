# Five free LLM API offers, in each company's words (checked 2026-12-05)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

| Company | What's free (their words) | Limits (their words) | The catch | Source |
|---|---|---|---|---|
| Google Gemini API | "Free of charge" on the Free Tier for some models (Gemini 3.8 Flash, 3.6 Flash, 3.5 Flash-Lite, 3.1 Flash-Lite) | Not on the pricing page | Free plan: "Content used to improve our products" | https://aistudio.google.com/docs/pricing |
| OpenRouter | ":free variant allows you to access free versions of models" | Under 10 credits bought: 20 per minute, 50 per day. At least 10: 20 per minute, 1000 per day | "Fallbacks to paid models are billed" | https://openrouter.ai/docs/api/reference/limits |
| Groq | A "Free tier" (billing FAQ) | The public table shows "the base limits for the Developer plan"; free limits are on your account's limits page | Free numbers not on the public page | https://console.groq.com/docs/rate-limits |
| Cerebras | "$5 in free credits after adding a verified payment method" | Free Trial: gpt-oss-120b 5 requests per minute | Credits "expire 30 days after they're granted" | https://inference-docs.cerebras.ai/support/rate-limits |
| NVIDIA NIM | Developer Program members "have free access to NIM API endpoints for prototyping" | Not stated on that page | "for prototyping, research, development and testing purposes only" | https://docs.api.nvidia.com/nim/docs/product |

FreeLLMAPI (github.com/tashfeenahmed/freellmapi, MIT) pools keys like these behind one link. Its README: "This project is for personal experimentation and learning, not production." Each company's terms "still apply when the traffic is proxied through this project".
