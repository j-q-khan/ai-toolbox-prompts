# Full code: Claude AWS: Bedrock or Claude Platform on AWS? Which to Use

A side-by-side of both companies' own comparisons, written from Amazon's and Anthropic's docs (checked 2026-12-06), not run. Save it as bedrock-vs-claude-platform-on-aws.md. It quotes each company in its own words and never merges two views into one.

### bedrock-vs-claude-platform-on-aws.md (both companies' comparisons, dated)
```
# Amazon Bedrock or Claude Platform on AWS: both companies' own words (checked 2026-12-06)
From "Claude with AWS", Part 4. Save it as bedrock-vs-claude-platform-on-aws.md.
Pages change: open them on your day. Each line says whose page it is from.

## Who runs it
- Anthropic's page: "Unlike Amazon Bedrock, where AWS operates the inference stack, Anthropic operates Claude Platform on AWS."
- Anthropic's page: "Bedrock runs entirely on AWS-controlled infrastructure with AWS as the operating party."
- Status: AWS announced general availability on May 11, 2026. The Python client AnthropicAWS is "in beta" (both pages).

## Anthropic's comparison table (Platform / Bedrock bedrock-mantle / Bedrock bedrock-runtime)
- Who operates the stack: Anthropic / AWS / AWS
- API: Claude API (/v1/...) / Messages API at /anthropic/v1/messages / Converse and InvokeModel
- Feature availability: "Typically same-day as Claude API" / "Follows the Amazon Bedrock release schedule" / same
- Billing: AWS Marketplace / "AWS (native service)" / "AWS (native service)"
- Base URL: aws-external-anthropic.REGION.api.aws / bedrock-mantle.REGION.api.aws / bedrock-runtime.REGION.amazonaws.com
- SDK client: AnthropicAWS, in beta / AnthropicBedrockMantle / AnthropicBedrock
- Rate limits and quotas: managed by Anthropic / AWS / AWS
- Inference data processor: Anthropic / AWS / AWS

## AWS's comparison page (Platform / Bedrock; AWS's table shows bedrock-runtime only)
- Who operates the stack: Anthropic / AWS
- Feature availability: "Same-day as Claude API" / "Depends on AWS integration timeline"
- Agent Skills: Available / "Not available (requires code execution)"
- Beta features: pass through with anthropic-beta headers / "Requires AWS support"
- Data processors: "Anthropic and AWS" / "AWS"
- AWS: the Platform "is not covered by standard AWS compliance programs, certifications, or audit reports (such as SOC, ISO, or HIPAA eligibility)."
- AWS: "Choose Amazon Bedrock if your organization requires AWS-operated inference, AWS as the sole data processor, or coverage under AWS compliance programs (including FedRAMP High, IL4, IL5, SOC, ISO, and HIPAA eligibility)."

## Where the two companies word it differently
- Server-side tools on Bedrock:
  - Anthropic (Claude in Amazon Bedrock, bedrock-mantle): not supported: "Server-side tools (code execution, web search, web fetch, advisor)".
  - AWS (Inference endpoints page, all models): server-side and pre-configured tools are on bedrock-mantle, "other than web search, which is available on both endpoints for supported models".
  - AWS (Claude Opus 5.5 model card, both endpoints): "Server-side tool use (tool search only; regex and BM25)".
  - So: check the AWS model card for your model, and test in a test account.
- How Bedrock bills Claude:
  - AWS (Claude Opus 5.5 model card): "billed through AWS Marketplace. Charges appear on your AWS bill and in AWS Cost Explorer under the model provider (not under Amazon Bedrock)."
  - Anthropic (comparison table): Bedrock billing "AWS (native service)".
- Who processes your data on the Platform:
  - Anthropic: "Anthropic is the data processor for inference inputs and outputs."
  - AWS: "Both Anthropic and AWS act as independent data processors."
  - Anthropic: workspaces created from September 18, 2026 use AWS infrastructure for requests, inference and stored workspace content; for older workspaces, "Anthropic might process requests, store data, and run inference outside AWS."
  - AWS: "Data may not reside in AWS. Inference may route to Anthropic's primary cloud."
- Regions for the Platform:
  - Anthropic: "All AWS commercial regions are supported."
  - AWS (launch post, May 11, 2026): 17 Regions listed, from US East (N. Virginia) to Asia Pacific (Melbourne).

## What both companies' pages agree on
- Agent Skills and code execution: on the Platform, not on Bedrock. Anthropic's Bedrock page lists both as not supported; AWS's comparison lists Agent Skills on Bedrock as "Not available (requires code execution)".

## Other points, each from one company's page
- Endpoints: Anthropic's docs teach bedrock-mantle; AWS's endpoints page says "For most new applications, use the bedrock-runtime endpoint."
- Guardrails (AWS's model card for Claude Opus 5.5): supported on bedrock-runtime, not on bedrock-mantle.

## Model IDs (the docs' examples; model lists change)
- Platform: claude-opus-5-5 (Anthropic: "Model IDs are identical to the first-party Claude API.")
- Bedrock, bedrock-mantle: anthropic.claude-opus-5-5
- Bedrock, bedrock-runtime: global.anthropic.claude-opus-5-5, or us., eu., au., jp. before it

## Setup
- Bedrock (AWS): "Access to many Amazon Bedrock foundation models is enabled by default with the correct AWS Marketplace permissions." The identity needs aws-marketplace:Subscribe, aws-marketplace:Unsubscribe and aws-marketplace:ViewSubscriptions.
- Platform (Anthropic):
  1. In the AWS Console, open the Claude Platform on AWS service page and choose Sign up. This makes a new Anthropic organization tied to your AWS account; keys and settings from an existing Anthropic organization don't carry over.
  2. Create a workspace. "Workspaces are bound to a single AWS region." Its ID looks like wrkspc_01AbCdEf23GhIj.
  3. Once per account, an admin runs: aws iam enable-outbound-web-identity-federation ("This STS capability is disabled by default on every AWS account.")
  4. Your user needs aws-external-anthropic:CreateInference on the workspace, plus sts:GetWebIdentityToken and sts:TagGetWebIdentityToken (an API key also needs aws-external-anthropic:CallWithBearerToken).
- Without step 3, Anthropic says every request returns "Outbound web identity federation is disabled for your account" and calls it "the most common setup error". Without the two sts actions, "requests fail with a 403 permission_error whose message names the denied action".
- Moving from bedrock-mantle (Anthropic): "the request body format is already the Messages API. The changes are the base URL, SigV4 service name, model IDs, and the added anthropic-workspace-id header." The IAM actions move from bedrock-mantle to aws-external-anthropic, plus the two sts actions.

## Claude Code
- Bedrock: CLAUDE_CODE_USE_BEDROCK=1 and AWS_REGION, or the /setup-bedrock wizard (code.claude.com/docs/en/amazon-bedrock).
- Platform: CLAUDE_CODE_USE_ANTHROPIC_AWS=1, ANTHROPIC_AWS_WORKSPACE_ID and AWS_REGION (code.claude.com/docs/en/claude-platform-on-aws).
- Claude Code's docs: "Amazon Bedrock and Microsoft Foundry take precedence in provider routing, so unset CLAUDE_CODE_USE_BEDROCK and CLAUDE_CODE_USE_FOUNDRY if they're set."

## Before you try either
- Both bill by use. Use a test account with an AWS Budgets alarm (Billing and Cost Management, Budgets, Create budget, Use a template (simplified), Monthly cost budget).
- Never paste a key into a chat or a repo.
- Prices: aws.amazon.com/bedrock/pricing/ (Bedrock) and Anthropic's Claude Platform on AWS pricing page. Not copied here: they change.

## Sources (opened 2026-12-06)
- platform.claude.com/docs/en/build-with-claude/claude-platform-on-aws
- docs.aws.amazon.com/claude-platform/latest/userguide/cpa-vs-bedrock.html
- docs.aws.amazon.com/claude-platform/latest/userguide/welcome.html
- aws.amazon.com/about-aws/whats-new/2026/05/claude-platform-aws/
- platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock
- docs.aws.amazon.com/bedrock/latest/userguide/endpoints.html
- docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-5.html
- docs.aws.amazon.com/bedrock/latest/userguide/model-access.html
- code.claude.com/docs/en/claude-platform-on-aws
- code.claude.com/docs/en/amazon-bedrock
```
