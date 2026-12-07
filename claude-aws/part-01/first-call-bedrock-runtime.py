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
