# Sources: SaaS Pricing: What to Charge, and What Each User Costs You

Part 5 of the AI SaaS Business series. Checked January 2, 2027.

- Stripe, card fees, U.S. page: https://stripe.com/pricing "2.9% + $0.30 per successful transaction for domestic cards". The page changes by country
- Stripe, subscriptions, U.S. page: https://stripe.com/billing/pricing "0.7% of Billing volume", pay as you go
- Anthropic, model prices per million tokens: https://platform.claude.com/docs/en/about-claude/pricing Claude Haiku 5.5 was $0.10 in and $0.50 out (prompts up to 100,000 tokens); Sonnet 5.6 was $2 and $10; Opus 5.6 was $4 and $20
- Anthropic, pictures: https://platform.claude.com/docs/en/build-with-claude/vision a picture uses up to 4,784 tokens on Claude 4.7 and later models
- Anthropic, token counts in each reply: https://platform.claude.com/docs/en/build-with-claude/working-with-messages every reply has a "usage" part with "input_tokens" and "output_tokens"
- LiteLLM, the price file: https://raw.githubusercontent.com/BerriAI/litellm/main/model_prices_and_context_window.json 8,027 entries; its prices matched Anthropic's page for the three Claude models above
- LiteLLM, the repo: https://github.com/BerriAI/litellm MIT licence outside its enterprise folder; the program has published security advisories, one more reason to open only the file
- OpenRouter, models and prices: https://openrouter.ai/models its prices matched for the same three models
- Tako: https://takosolutions.com/industry/bakery/ photographs an invoice; "Free for one bakery, with no time limit"
- Ratatool: https://www.ratatool.com/pricing $29 a month billed monthly, or $24 billed yearly; AI invoice scanning, 30 pages a month
- Paddle: https://www.paddle.com/pricing 5% + 50 cents a transaction (in the price sheet only)
- Stripe, usage alerts: https://docs.stripe.com/billing/subscriptions/usage-based/alerts labelled public preview; the one-time alert "only triggers one time per customer" (in prompts.md only)
