# Full code: OpenCode Go vs Zen (Now Console): Which OpenCode Plan Costs Less?

This video's file, written 2026-12-08 from OpenCode's own docs and pages, not run. The copyable file in `guide/open-source-coding-agents-github/part-01/` matches this block byte for byte, and `BUILD-PROMPT.md` carries the build prompt above. Save the block as opencode-plans-sheet.md in any text editor.

### opencode-plans-sheet.md
```
# OpenCode Go vs OpenCode Console (formerly Zen): plans sheet (checked 2026-12-08)

Every price and limit below was copied from OpenCode's own pages on 2026-12-08. Prices and limits change: open each link and check before you pay. Lines marked "our arithmetic" are our own sums, not OpenCode's words. Nothing was signed up for, installed or run for this sheet. Save it as opencode-plans-sheet.md in any text editor.

## The names
- "OpenCode Zen" is the old name. https://opencode.ai/zen now redirects to https://opencode.ai/console/models
- The docs call the pay-as-you-go service "OpenCode Console". The pricing page calls its catalogue "OpenCode Models".
- Both Go and Console are optional. The docs: "It's completely optional and you don't need it to use OpenCode."
- Both connect the same way: run /connect in OpenCode, select OpenCode, sign in, then run /models.

## OpenCode Go plans (https://opencode.ai/docs/console/go/)
| Plan | Price when checked, 2026-12-08 |
|---|---|
| Go | $10/month |
| Go Plus | $40/month |
| Go Teams | $20/member/month, 2-member minimum ($40/month minimum) |

- Go and Go Plus cover the member who subscribes and the workspace's API keys.
- Cancel: "Your plan stays active until the end of the period you paid for." Refund: "You may qualify if you ask within 14 days of the charge and have used almost none of that period's allowance." (https://opencode.ai/console/go)

## Go limits (https://opencode.ai/docs/console/go/)
- "The 5-hour limit is 20% of your monthly allowance. The window starts when you first use your allowance and lasts five hours."
- "The weekly limit is 50% of your monthly allowance. It resets on Monday at 00:00 UTC."
- "Your monthly allowance resets when a new paid period starts."
- "Each model's monthly limit shows how much usage your plan covers if you use only that model over the month."
- "For example, $1.50 of usage on a model with a $15 limit uses 10% of your monthly allowance."
- Past a limit: "you can use a free model or turn on Extra Usage to use your Console credits until you have allowance available again." Go Teams starts with Extra Usage on.
- "Usage limits may change as we learn from early usage and feedback."

## Some Go models (https://opencode.ai/console/go, "30 models")
| Model | Est. requests per 5 hours, Go / Go Plus (the page's figures) | Monthly limit, Go / Go Plus |
|---|---|---|
| Kimi K3 | 98 / 392 | $15 / $60 |
| Gemini 4 Argon | 142 / 566 | $15 / $60 |
| DeepSeek V4 Pro | 1,040 / 4,180 | $15 / $60 |
| GLM-5.3 | 2,640 / 5,280 | $200 / $400 |
| Claude Haiku 5.5 | 3,850 / 15,400 | $15 / $60 |
| GPT-6 Luna | 4,230 / 16,900 | $15 / $60 |
| DeepSeek V4.1 Flash 1017 | 43,300 / 86,700 | $100 / $200 |

- Claude Sonnet and Claude Opus are not on Go's list.
- Our arithmetic: the lowest Go monthly limit on the list is $15, so Go's $10 covers at least $15 of use on any one listed model. Go counts usage at Go's token prices, which the docs say "are the same for Go, Go Plus, and Go Teams".
- Apps must send a session ID to use Go. Validated on the page: Claude Code, Codex, Hermes and Pi.

## OpenCode Console, pay as you go (https://opencode.ai/console/models)
Prices per 1 million tokens, input / output, when checked 2026-12-08:
| Model | Input | Output |
|---|---|---|
| Claude Opus 5.5 | $4.00 | $20.00 |
| Claude Sonnet 5.5 | $2.00 | $10.00 |
| Claude Haiku 5.5 | $0.10 | $0.50 |
| Gemini 4 Argon | $2.00 | $10.00 |
| DeepSeek V4 Pro | $1.74 | $3.48 |
| GLM-5.3 (shown "60% off", list $1.40 / $4.40) | $0.56 | $1.76 |
| DeepSeek V4.1 Flash (shown "60% off", list $0.30 / $1.20) | $0.12 | $0.48 |

- "A processing fee of 4.6% + $0.31 is added to each credit purchase to cover payment costs; we don't charge anything beyond that." (https://opencode.ai/docs/console/models/)
- The docs' price table showed Gemini 4 Argon at $4.00 / $20.00 on the same day; the prices above are the pricing page's.

## Privacy
- Go: "By default, paid endpoints that train on request data are blocked, and allowed regions are Europe & United States." Owners and admins can change this in Settings › Privacy. (https://opencode.ai/docs/console/go/)
- Console: "All our models are hosted in the US and EU. Our providers follow a zero-retention policy and do not use your data for model training, with the following exceptions" (https://opencode.ai/docs/console/models/). Some of those exceptions, in the docs' words:
  - "Big Pickle: During its free period, collected data may be used to improve the model."
  - "Tidepool Alpha Free: During its free period, collected data is retained and used to improve the model." (Seaglass Alpha Free and Iceman Free: the same words.)
  - "Flint 40B Free: During its free period, collected data may be used to improve the model. Data is retained for 30 days."
  - "SubQ Savant 1.4 Free: Not used for model training, but requests are retained and may be reviewed by the provider to detect misuse."
  - Nemotron 3.5 Lightning Free and Super VL Free (NVIDIA free endpoints): "Trial use only — do not submit personal or confidential data."
- Free models are free "for a limited time". To hide them in OpenCode, set the environment variable OPENCODE_DISABLE_FREE_MODELS=1.

## Pay for Go from credit
- "Owners and admins can pay for Go, including renewals and upgrades, from the workspace's credit. Choose Credit" as the payment method. (https://opencode.ai/docs/console/go/)

## Your own month (fill in)
| | Your numbers |
|---|---|
| Model you use most | |
| Its Go monthly limit (Go page) | |
| Hours you code a week | |
| Your pay-as-you-go spend last month, from your usage history | |
| Plus the fee: spend × 1.046 + $0.31 (one purchase) | |
| Under $10 a month? Pay as you go may cost less. Over, on a Go model? Go may cost less. | |
| Date you checked these numbers | |
```
