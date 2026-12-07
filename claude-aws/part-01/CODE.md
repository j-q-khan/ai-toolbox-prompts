# Full code: AWS Bedrock Tutorial: Use Claude in Amazon Bedrock (Setup, First API Call, Cost)

The docs' first call on the Mantle endpoint, the same call on bedrock-runtime, a minimal IAM policy and a cost checklist, written from Anthropic's and Amazon's docs (checked 2026-12-06), not run. No key, account number or real ARN appears. iam-policy-minimal.json has no room for comments, so its notes are here: save it as iam-policy-minimal.json; it allows only bedrock-mantle:CreateInference, the one action Anthropic's docs name for calls on Mantle; "Resource": "*" is the simplest form, and Anthropic's docs advise granting it "only on the allowed model ARNs", so narrow it once you know your model's ARN from AWS's model card; a Bedrock API key also needs bedrock-mantle:CallWithBearerToken; attach it to a role, not to a long-term key's user.

### 1. first-call-bedrock.py (Anthropic's Mantle example, region from your settings)
```python
# first-call-bedrock.py: one message to Claude in Amazon Bedrock, on the bedrock-mantle endpoint.
# From "Claude with AWS", Part 1. Written from Anthropic's page "Claude in Amazon Bedrock" (checked 2026-12-06), not run.
# How to save it: in a new scratch folder, open a text editor, paste this file, save it as first-call-bedrock.py.
# Needs: Python, and Anthropic's package with its Bedrock part:  pip install -U "anthropic[bedrock]"
# Region: set AWS_REGION first (the docs: if it isn't set, the SDK tries AWS_DEFAULT_REGION).
#   Windows (PowerShell):  $env:AWS_REGION = "us-east-1"
#   Mac (Terminal):        export AWS_REGION=us-east-1
# Credentials: your usual AWS credential chain (for example the AWS CLI's profile). Nothing secret goes in this file.
# If AWS_BEARER_TOKEN_BEDROCK is set, the docs say it takes priority over your other AWS credentials.
# Permission: bedrock-mantle:CreateInference (see iam-policy-minimal.json). A call costs money: set a budget first.
# Model: the docs' example. Model lists change: check the docs' "Supported models" table.
# Access: the docs' table marks this model "See Access". If calls are still denied after a few minutes, your account
# may not meet its criteria: try model="anthropic.claude-opus-4-8" (Claude Opus 4.8), which the docs say is "open to all".
# Run:  python first-call-bedrock.py
from anthropic import AnthropicBedrockMantle

client = AnthropicBedrockMantle()

message = client.messages.create(
    model="anthropic.claude-opus-5-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello, Claude"}],
)
print(next(block.text for block in message.content if block.type == "text"))
```

### 2. first-call-bedrock-runtime.py (the same call on bedrock-runtime, the endpoint AWS recommends for most new apps)
```python
# first-call-bedrock-runtime.py: the same message on the bedrock-runtime endpoint.
# From "Claude with AWS", Part 1. Written from Anthropic's page "Claude on Amazon Bedrock (legacy endpoint)" and AWS's
# "Inference endpoints" page (checked 2026-12-06), not run. AWS: "For most new applications, use the bedrock-runtime
# endpoint." Anthropic's docs call this endpoint legacy. Both, AWS says, run on the same Mantle inference engine.
# Save it as first-call-bedrock-runtime.py next to the first file. Same install line and AWS_REGION as above.
# The model ID needs a prefix here. global. has no pricing premium; a regional prefix (us., eu., au., jp.) costs
# 10 percent more on Claude 4.5 and later models, outside AWS GovCloud (Anthropic's docs).
# Permission here: bedrock:InvokeModel (AWS's "Inference endpoints" page), not the bedrock-mantle action.
# Run:  python first-call-bedrock-runtime.py
from anthropic import AnthropicBedrock

client = AnthropicBedrock()

message = client.messages.create(
    model="global.anthropic.claude-opus-5-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello, Claude"}],
)
print(next(block.text for block in message.content if block.type == "text"))
```

### 3. iam-policy-minimal.json (one permission for Claude on Mantle)
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ClaudeOnBedrockMantle",
      "Effect": "Allow",
      "Action": ["bedrock-mantle:CreateInference"],
      "Resource": "*"
    }
  ]
}
```

### 4. bedrock-cost-checklist.md (what it costs and what's free, dated)
```markdown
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
```
