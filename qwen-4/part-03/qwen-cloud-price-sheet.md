# Qwen Cloud: free quota, prices and plans, as checked on 11 December 2026

Part 3 of the Qwen 4: Local vs Cloud series. Every figure below was copied from Qwen Cloud's or Alibaba Cloud's own pages on 11 December 2026. Prices change: check the page named next to each row before you rely on it. Nothing here was signed up for, bought or run for the video. Not affiliated with Alibaba, Alibaba Cloud or Qwen.

## 1. The free quota for new users (Qwen Cloud's words)

Source: https://docs.qwencloud.com/resources/free-quota

- "Each model … has its own free quota, typically 1,000,000 tokens."
- "Free quota is typically valid for 90 days". For new users it counts from the account activation date; "For models released after you sign up, the 90-day period starts from the model's release date."
- "Free quota is available only in the Singapore region." Calls in other regions "are billed on a pay-as-you-go basis from the first token."
- How to get it: "Sign up for QwenCloud and complete your payment information to activate your free quota."
- It counts what you send and what you get back together: "a single combined total for input tokens and output tokens".
- Use a pay-as-you-go key: "Model calls made with Token Plan dedicated API keys (`sk-sp-`) directly consume Token Plan Credits, not free quota."
- Some models have lost it: "new users will no longer receive a free quota for the model". The page's "Removed free quotas" list (dated tabs) includes, among others, qwen3.7-max and qwen3.7-flash (2026-11-19), qwen3.8-max-0902 and kimi-k3 (2026-11-15), qwen-plus and qwen-flash.
- "After your free quota is exhausted, calls are billed on a pay-as-you-go basis."
- To stop at the free quota: "When Free quota only is enabled, model calls are blocked after quota exhaustion and no charges are incurred." "Free quota only is disabled by default." Turn it on at the Free Tier page, https://home.qwencloud.com/benefits ("Enable all models" for every model at once).

## 2. Pay-as-you-go prices, Singapore, per million tokens (standard list prices)

Source: https://docs.qwencloud.com/developer-guides/getting-started/model-prices ("Prices are listed in USD and are **standard (list) prices**"; "Input prices in the tables do not include context cache prices"). Input = tokens you send; output = tokens the model writes back, including its thinking ("Chain-of-thought + response").

| Model ID | Deployment scope (where it runs) | Input, per million tokens | Output, per million tokens | Free quota (Singapore) |
|---|---|---|---|---|
| qwen4-max | International: "Nodes outside the Chinese mainland" | $1.5 | $4.5 | 1 million tokens |
| qwen4-max | Global: "Any available node, including the Chinese mainland and other regions" | $1.413 | $4.24 | none ("-") |
| qwen4-35b-a3b (the open Qwen 4 model) | International | $0.06 | $0.36 | 1 million tokens |

Which row you pay depends on your workspace's deployment scope, chosen when the workspace is made: "In Singapore, choose **International** or **Global**", and "The scope you select for a workspace cannot be changed after the workspace is created" (https://docs.qwencloud.com/developer-guides/administration/workspace). For the free quota on qwen4-max, use an International workspace. All rows are the 0 to 1M input-token tier. The free-quota column's validity, in the page's words: "within 90 days from the date you activate QwenCloud, the model is released, or your application is approved (whichever is later)".

For comparison, OpenRouter (a separate service that resells many makers' models on one key) listed qwen/qwen4-max at $1.425 / $4.275 and qwen/qwen4-35b-a3b at $0.024 / $0.144 per million tokens on 11 December 2026 (https://openrouter.ai/api/v1/models).

## 3. Monthly plans (not for your own code)

### Token Plan Individual (Qwen Cloud)

Sources: https://www.qwencloud.com/pricing/token-plan ; https://docs.qwencloud.com/token-plan/personal/token-plan-personal-overview ; https://docs.qwencloud.com/token-plan/token-plan-permissions-and-usage

| Plan | Price per month | Limited-time new-user price | Credits per month | Agents at once |
|---|---|---|---|---|
| Lite | $6 | $3 | 20,000 | 1-2 |
| Essential | $10 | $5 | 45,000 | 2-3 |
| Standard | $18 | - | 80,000 | 3-4 |
| Pro | $43 | - | 200,000 | 6-8 |

- Pricing page: "Individual Lite / Essential plans are normally from $6/month"; "The final price is subject to the actual amount at checkout after logging in."
- The new-user price "is available until 00:00:00 on January 1, 2027 (UTC+8)".
- qwen4-max is on its supported-models list.
- The catch: Token Plan is "for interactive use only in coding tools and agent tools" and "must not be used for automation scripts, custom application backends, or any non-interactive batch call scenarios".
- "Individual does not currently support cancellation." Token Plan is Singapore only and uses its own key (`sk-sp-`) and link.

### Coding Plan (Alibaba Cloud Model Studio)

Source: https://www.alibabacloud.com/help/en/model-studio/coding-plan

- Pro Plan: "$ 50 /Month(s)", "Limited-time offer: Limited quota, first come, first served."
- Limits: "6,000 requests every 5 hours", "45,000 requests per week", "90,000 requests per month".
- "API calls are strictly prohibited": "The plan can only be used in coding tools". The service "is non-refundable".
- Models: qwen3.7-plus, qwen3.6-plus, kimi-k2.5, glm-5, MiniMax-M2.5, qwen3.5-plus; "Models not listed above are not supported." Qwen 4 isn't on the list.
- Lite "stopped accepting new purchases as of 00:00:00, March 20, 2026 (UTC+08:00)".

## 4. Where your data is kept (Qwen Cloud's words)

Sources: https://docs.qwencloud.com/developer-guides/security-compliance/data-security ; https://docs.qwencloud.com/developer-guides/getting-started/regions

- Where request data is stored: "The region whose endpoint you call."
- Where the model runs depends on the workspace's deployment scope. In Singapore: International = "Nodes outside the Chinese mainland"; Global = "Any available node, including the Chinese mainland and other regions". "A workspace's scope is set when the workspace is created and cannot be changed afterward."
- Encryption: "TLS 1.2 or later for all API connections"; "AES-256 encryption for stored data (API keys, account information)".
- Qwen Cloud's data-security page says nothing about training on your data or how long it's kept.

## 5. Your key and link (Qwen Cloud's API key page)

Source: https://docs.qwencloud.com/api-reference/preparation/api-key

- Path: pick the region (top-right corner) → API Keys → Create API key → enter a description → Generate Key. "the full key is only shown once."
- Pay-as-you-go keys look like `sk-ws-xxxxx`; Token Plan keys `sk-sp-xxxxx`. "The two key types are not interchangeable".
- Singapore link for OpenAI-compatible code: `https://ap-southeast-1.maas.qwencloudapi.com/compatible-mode/v1`. "A pay-as-you-go key also works only with the endpoint of the region where it was created."
- "Never share your API key".
