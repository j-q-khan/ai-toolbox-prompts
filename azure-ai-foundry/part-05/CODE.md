# Full code: Azure AI Foundry Pricing: What Models, Agents and Search Cost, and How to Test Your App

The files to copy, written from Anthropic's pricing page and Microsoft Learn's cost, cost control, playground and evaluation pages (checked 2026-11-30). None was run for this video; the script was only checked with `python -m py_compile`, and the test file with Python's `json` module.

### 1. foundry_cost_estimate.py
```
# foundry_cost_estimate.py: work out a month's Claude token cost on Microsoft Foundry,
#   in dollars and in Claude Consumption Units (CCU). Test only: no network, no keys, made-up numbers.
# Rates are Anthropic's per-million-token prices as checked on 2026-11-30 at
#   https://platform.claude.com/docs/en/about-claude/pricing
#   Prices change: check that page and update RATES before you rely on the result.
# Foundry bills Claude in CCU; Anthropic converts dollars to CCU at $0.01 each.
#   US Data Zone Standard deployments cost 1.1x (Anthropic). Caching, tools and discounts are ignored.
# To save it: paste into Notepad, set the box called Save as type to All files, save as foundry_cost_estimate.py.
#   On a Mac: TextEdit, Format, Make Plain Text, then save.
# Run it (PowerShell on Windows, Terminal on Mac), Python 3.10 or newer, nothing to install:
#   python foundry_cost_estimate.py
#   python foundry_cost_estimate.py --model sonnet-5.5 --questions 5000 --tokens-in 1500 --tokens-out 400
#   python foundry_cost_estimate.py --us-data-zone
import argparse
import sys

CHECKED = "2026-11-30"
CCU_PRICE = 0.01        # dollars per Claude Consumption Unit (Anthropic)
US_DATA_ZONE = 1.1      # multiplier for US Data Zone Standard (Anthropic)

# Dollars per million tokens: (input, output).
RATES = {
    "haiku-5.5": (0.10, 0.50),   # prompts up to 100,000 tokens only
    "sonnet-5.5": (2.00, 10.00),
    "opus-5.5": (4.00, 20.00),
}
HAIKU_PROMPT_LIMIT = 100_000

parser = argparse.ArgumentParser(description="Claude cost on Foundry, in dollars and CCU. Test only.")
parser.add_argument("--model", choices=sorted(RATES), default="opus-5.5")
parser.add_argument("--questions", type=int, default=1000, help="questions a month")
parser.add_argument("--tokens-in", type=int, default=2000, help="input tokens per question")
parser.add_argument("--tokens-out", type=int, default=500, help="output tokens per question")
parser.add_argument("--us-data-zone", action="store_true", help="price a US Data Zone Standard deployment (1.1x)")
args = parser.parse_args()

if min(args.questions, args.tokens_in, args.tokens_out) < 0:
    sys.exit("Use zero or more for questions and tokens.")
if args.model == "haiku-5.5" and args.tokens_in > HAIKU_PROMPT_LIMIT:
    sys.exit("Haiku 5.5 prompts over 100,000 tokens use higher rates: check Anthropic's pricing page.")

rate_in, rate_out = RATES[args.model]
multiplier = US_DATA_ZONE if args.us_data_zone else 1.0
tokens_in = args.questions * args.tokens_in
tokens_out = args.questions * args.tokens_out
cost_in = tokens_in / 1_000_000 * rate_in * multiplier
cost_out = tokens_out / 1_000_000 * rate_out * multiplier
total = cost_in + cost_out

print(f"Claude {args.model}, rates checked {CHECKED}" + (", US data zone (1.1x)" if args.us_data_zone else ""))
print(f"Input:  {tokens_in:,} tokens = ${cost_in:,.2f}")
print(f"Output: {tokens_out:,} tokens = ${cost_out:,.2f}")
print(f"Total:  ${total:,.2f} = {total / CCU_PRICE:,.0f} CCU")
```

### 2. test_bakery_eval.jsonl
```
{"query": "What time does Test Bakery open on Sundays?", "response": "Test Bakery opens on Sundays from 8 a.m. to 2 p.m.", "context": "Test Bakery opens Monday to Saturday from 7 a.m. to 6 p.m., and on Sundays from 8 a.m. to 2 p.m.", "ground_truth": "Sundays from 8 a.m. to 2 p.m."}
{"query": "How much notice do cake orders need?", "response": "Cake orders need a week's notice.", "context": "Orders for cakes need two days' notice.", "ground_truth": "Two days' notice."}
{"query": "Is there a wheat-free loaf?", "response": "Yes, a seeded wheat-free loaf is baked every Friday.", "context": "Do you sell wheat-free bread? Yes, a seeded wheat-free loaf is baked every Friday.", "ground_truth": "Yes, a seeded wheat-free loaf, every Friday."}
```

### 3. foundry-cost-cap-checklist.md
```
# Microsoft Foundry cost-cap checklist (Test Bakery, test only)

Prices were checked on 2026-11-30 and change: check each source before you build.
Never put a key, a subscription ID, a tenant ID or a real bill into this file.

## What bills
- [ ] Claude: Anthropic's per-million-token rates, in and out (https://platform.claude.com/docs/en/about-claude/pricing).
      On 2026-11-30: Haiku 5.5 $0.10 / $0.50 (prompts up to 100,000 tokens; higher above), Sonnet 5.5 $2 / $10, Opus 5.5 $4 / $20.
- [ ] Claude on Foundry is billed in Claude Consumption Units: $0.01 each (Anthropic); one CCU line on your Azure bill.
- [ ] US Data Zone Standard (Hosted on Azure Claude): 1.1x the price (Anthropic).
- [ ] Claude 4.7 and later: about 30% more tokens for the same text (Anthropic). Re-count tokens when you switch models.
- [ ] Agents: you pay for the model calls they make and the tools and resources they use; tool calls add model turns (Microsoft Learn, Billing concepts).
- [ ] Tool prices (Code Interpreter, file search, web search): Foundry Agent Service pricing page (https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/).
- [ ] Foundry IQ (Azure AI Search), East US list price on 2026-11-30: Free $0 an hour; Basic $0.101 an hour, every hour it exists. Delete what you don't use.
- [ ] Playground evaluations are on by default and billed: agents playground, Metrics (upper right), unselect all evaluators.

## Add it up before you deploy
- [ ] Azure pricing calculator (https://azure.microsoft.com/pricing/calculator/): search the product that serves your model (such as Azure OpenAI), select it, region, model, deployment type, monthly input tokens, monthly output tokens.
- [ ] Add each other product (such as Foundry IQ). Save or export, and compare with billed costs later.
- [ ] Claude: multiply your tokens by Anthropic's per-model rates (foundry_cost_estimate.py does this).

## Cap it
- [ ] A Cost Management budget (Azure portal: Subscriptions, your subscription, Budgets, Add) sends an email alert. "Resources aren't affected, and your consumption isn't stopped." Cost data is 8 to 24 hours behind.
- [ ] Foundry cost control (preview): in your project, Monitor, then Cost Control. Budget in dollars or tokens, a reset period, Block usage at 100%.
- [ ] Blocked requests return HTTP 429 with x-ms-budget-cause: budget_exceeded until the next reset, a higher budget, or removing the cost control.
- [ ] In this preview, Claude isn't supported, and agent tool charges aren't counted. For Claude, the budget alert is your guard.
- [ ] Delete a project's own cost controls before you delete the project: in this preview, a project that has cost controls can't be deleted (HTTP 409, CostControlInUse), and deleting its resource group doesn't finish until you delete them.
- [ ] Seeing cost needs Cost Management Reader or Reader on the resource group or subscription; no Foundry role shows cost.

## Test the answers
- [ ] A judge model: an Azure OpenAI model deployed (Microsoft's example: gpt-4.1-mini). It counts against your quota. Role: Foundry User.
- [ ] Foundry portal: from the left pane, Evaluation, then Create. Target: Agent. Scope: Individual turns. Data: Synthetic (needs a model with Responses API capability), number of rows, a prompt describing the questions.
- [ ] Testing criteria: Groundedness and Relevance are preselected; add Violence, Sexual, Self-harm, Hate/Unfairness. Name it. Submit.
- [ ] Status in the Evaluation list: In Progress, Completed, Partial or Failed. Select the name for scores.
- [ ] Quota exceeded? A smaller dataset, wait for quota to refresh, or a smaller judge model.
- [ ] Saved answers? Evaluate them in bulk as a dataset (Target: Dataset; CSV or JSONL; fields query, response, context, ground_truth; see test_bakery_eval.jsonl). Microsoft: https://learn.microsoft.com/en-us/azure/foundry/how-to/evaluate-generative-ai-app

## Clean up
- [ ] Delete test cost controls first, then test deployments, the search service and any resource group made only for testing.
```
