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
