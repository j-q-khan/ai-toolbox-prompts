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
