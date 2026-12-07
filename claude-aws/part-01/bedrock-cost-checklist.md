# Claude on Amazon Bedrock: cost checklist (facts checked 2026-12-06)
From "Claude with AWS", Part 1. Save it as bedrock-cost-checklist.md. Prices change: open the pages on your day.

## Before your first call: a budget alarm (AWS's "Using a budget template (simplified)" page)
1. Open the Billing and Cost Management console at console.aws.amazon.com/cost-management/
2. In the navigation pane, choose Budgets.
3. At the top of the page, choose Create budget.
4. Under Budget setup, choose Use a template (simplified).
5. Under Templates, choose Monthly cost budget: "A monthly budget that notifies you if you exceed, or are forecasted to exceed, the budget amount."
6. Set the amount and the email that gets the alert, then choose Create budget.
Use a test account. Never paste a key into a chat or a repo.

## Per-token prices
- On AWS's Bedrock pricing page: aws.amazon.com/bedrock/pricing/ (choose Anthropic). Not copied here: they change.

## How you pay, in AWS's words (pricing page, 2026-12-06)
- Tiers: "Standard, Flex, Priority, and Reserved tiers".
- "Flex tier pricing is at 50% discount to Standard tier pricing".
- "Priority tier pricing is at 75% premium to Standard tier pricing".
- Batch: "batch inference at a 50% lower price compared to on-demand inference pricing" for select models.
  Anthropic's docs list Message Batches as not supported on the bedrock-mantle endpoint.
- "Starting October 7, 2026, cache read pricing for Claude Sonnet 5.5 is reduced by 50% from the prior rate."

## Global or regional (Anthropic's docs)
- Global: "No pricing premium."
- Regional: "a 10 percent pricing premium over global endpoints" (on bedrock-runtime: a us., eu., au. or jp. prefix,
  Claude 4.5 and later, outside AWS GovCloud).

## Where the charges show (AWS's Claude Opus 5.5 model card)
- "billed through AWS Marketplace. Charges appear on your AWS bill and in AWS Cost Explorer under the model provider
  (not under Amazon Bedrock)."

## What's free (AWS Free Tier page, 2026-12-06)
- "When you create a new AWS Free Tier account, you get $100 in credits immediately. As you explore key services, you
  can earn up to $100 more. That's up to $200 over 6 months".
- Amazon Bedrock card: "Use credits to access Amazon Bedrock features in both Free and Paid plans."
- The free account "closes on its own 6 months after you open it or when your credits run out, whichever comes first."
- That is credit for a new account; Claude itself is billed by use. Check how credits apply to Marketplace-billed models first.
