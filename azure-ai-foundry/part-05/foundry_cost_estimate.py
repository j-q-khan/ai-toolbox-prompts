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
