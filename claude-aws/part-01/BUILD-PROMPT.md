Paste this into Claude Code, Anthropic's coding assistant, opened in a new, empty scratch folder. It writes small files there and asks before every change. It never runs a call. Written from Amazon's and Anthropic's docs, not run.

Goal: make me first-call-bedrock.py, a minimal script that sends one message to Claude in Amazon Bedrock on the bedrock-mantle endpoint, and explain the one IAM permission it needs.
Rules:
1. Work only in this folder. Don't open, change or delete any file outside it, and don't install anything without asking me first.
2. Before you write anything, show me your plan in three lines and wait for my OK.
3. Follow Anthropic's page platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock: install with pip install -U "anthropic[bedrock]", import AnthropicBedrockMantle, call client.messages.create with model "anthropic.claude-opus-5-5" (the docs' example; tell me to check the docs' model table, because model lists change), max_tokens=1024 and one user message, then print only the text of the reply.
4. Create the client with no region argument, so it takes the region from the AWS_REGION environment variable (the docs say it falls back to AWS_DEFAULT_REGION). If neither is set, print one plain line saying so and stop.
5. Credentials come only from my AWS credential chain. Never put a key, secret or account number in the file, never print one, and never write one to disk. Tell me that if AWS_BEARER_TOKEN_BEDROCK is set, the docs say it takes priority over my other credentials.
6. Catch the SDK's errors and print one plain line for each: access denied (the first use can take up to 2 minutes to subscribe, or my identity lacks the AWS Marketplace permissions or bedrock-mantle:CreateInference, or my account doesn't meet the model's access criteria, in which case suggest anthropic.claude-opus-4-8, which the docs say is "open to all"), a missing region, and anything else with its status code. Never print the full response.
7. Write iam-policy-minimal.json with one Allow statement for bedrock-mantle:CreateInference, and explain in plain words: what the permission allows, why AWS says to use IAM roles or temporary credentials for production apps, that a Bedrock API key also needs bedrock-mantle:CallWithBearerToken, and that long-term keys are "Recommended only for exploration".
8. Don't run the script yourself, because a call costs money. Tell me to set a monthly cost budget in AWS Budgets first, and how to run it on Windows (PowerShell) and on a Mac (Terminal) with AWS_REGION set.
9. Ask me before every file change, and change nothing else.
Output: first-call-bedrock.py, iam-policy-minimal.json, and a one-line summary of what you made.
