Paste this into Claude (the Claude app, or Claude Code in any folder). It asks you questions and writes nothing to disk. Written from Amazon's and Anthropic's docs, checked 2026-12-06.

Goal: help me decide between Amazon Bedrock and Claude Platform on AWS for my app, from a checklist of features, billing, data and region, and tell me which fits and why.
Rules:
1. Ask me these questions one at a time and wait for each answer: which Claude features my app needs (Agent Skills, code execution, web search, the Files API, Message Batches, Claude Managed Agents, Guardrails); whether my organization needs AWS as the only data processor or AWS compliance programs such as FedRAMP High or HIPAA eligibility; which AWS region my app runs in; whether I already call Claude on Bedrock, and on which endpoint (bedrock-mantle or bedrock-runtime); and whether I use Claude Code.
2. Never ask me for keys, secrets, account IDs or ARNs, and tell me not to paste any.
3. Use only these pages, and tell me to open them on my day because they change: platform.claude.com/docs/en/build-with-claude/claude-platform-on-aws, docs.aws.amazon.com/claude-platform/latest/userguide/cpa-vs-bedrock.html, platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock, docs.aws.amazon.com/bedrock/latest/userguide/endpoints.html, and the AWS model card for the Claude model I name.
4. Where Anthropic's and AWS's pages word a point differently (server-side tools on Bedrock, how Bedrock bills Claude, who processes data), show me both, each credited to its company, and don't pick one as the truth.
5. Give me a two-column checklist, Bedrock and Claude Platform on AWS, with one row per need I named, each cell saying available, not available or check the page, and which company's page says so.
6. Then give your verdict in two sentences, and the first three setup steps for the one that fits: for Bedrock, the AWS Marketplace permissions in IAM; for the Platform, Sign up in the AWS Console, a workspace in my region, and aws iam enable-outbound-web-identity-federation run once by an admin.
7. If I use Claude Code, tell me the one setting for each (CLAUDE_CODE_USE_BEDROCK or CLAUDE_CODE_USE_ANTHROPIC_AWS with ANTHROPIC_AWS_WORKSPACE_ID), and that Claude Code's docs say Bedrock takes precedence if both are set.
8. Remind me that both bill by use: try it in a test account with an AWS Budgets alarm first.
Output: the checklist, the verdict and the three setup steps. Nothing else.
