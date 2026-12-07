# Full code: AWS AgentCore Tutorial: Run a Claude Agent on Amazon Bedrock AgentCore

Written for this video from AWS's AgentCore docs and the AgentCore CLI (@aws/agentcore 1.6.0), checked 2026-12-06. Commands are the docs' own; nothing here was run. Use a test account with a budget alarm.

### 1. agentcore-quickstart.md
```
# AgentCore quickstart: every command (AgentCore CLI @aws/agentcore 1.6.0, checked 2026-12-06)
# From AWS's quickstart: docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-get-started-cli.html
# Test account only. Set an AWS Budgets alarm first. Never paste keys into a chat or a repo.

## You need
- Node.js 20.12 or later (npm comes with it):   node --version
- Python 3.10 or later:                          python3 --version
- uv (installs the agent's Python packages):     docs.astral.sh/uv/getting-started/installation
- AWS credentials for a test account, set up with the AWS CLI, environment variables or a profile
- IAM permissions for AgentCore and for assuming the CDK bootstrap roles (see runtime-permissions.html in the docs)

## 1. Install the AgentCore CLI
    npm install -g @aws/agentcore
    agentcore --version

    # An error instead of a version? The deprecated pip starter toolkit is in the way:
    pip uninstall bedrock-agentcore-starter-toolkit
    # then open a new terminal and run agentcore --version again

## 2. Create the agent (the template flag matters: without it you get a managed harness)
    agentcore create --name MyAgent --template agent-python-strands

## 3. The model: app/agent/model/load.py (rendered by the template, Bedrock default)
    from strands.models.bedrock import BedrockModel
    # ... inside load_model():
        return BedrockModel(model_id="global.anthropic.claude-sonnet-5-5")

    # Another Claude model: change the model_id to an ID from Anthropic's Bedrock docs.

## 4. Test it on your computer (each message still calls Claude on Bedrock: billed per token)
    cd MyAgent
    agentcore dev --mode browser

## 5. Build, deploy and check (the first deploy is slow: it prepares your account for the CDK)
    agentcore build
    agentcore deploy
    agentcore status

## 6. Call your deployed agent
    agentcore invoke --runtime agent --payload '{"prompt":"Hello, what can you do?"}'

## 7. Errors from the last half hour only
    agentcore logs runtime --since 30m --level error

## 8. Clean up (both commands: remove alone deletes nothing in AWS)
    agentcore remove all --yes
    agentcore deploy --yes
```

### 2. agentcore-services.md
```
# Amazon Bedrock AgentCore services, in AWS's words (checked 2026-12-06)
# Source: docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html

## The four a first agent meets
- Runtime: "A secure, serverless runtime environment purpose-built for deploying and scaling dynamic AI agents and tools."
- Memory: "short-term memory for multi-turn conversations and long-term memory that persists across sessions". The quickstart's template adds one.
- Gateway: "A secure way to convert your APIs, Lambda functions, and existing services into Model Context Protocol (MCP)-compatible tools and also connect to pre-existing MCP servers".
- Identity: "A secure, scalable agent identity, access and authentication management service which is compatible with existing identity providers".

## The rest, in the docs' order
- Harness: "A managed agent loop that lets you define and invoke AI agents with a single API call." (What agentcore create makes when you leave out --template.)
- Code Interpreter: "An isolated sandbox environment for agents to execute code".
- Browser: "A fast and secure cloud-based browser runtime environment to enable AI agents to interact with web applications".
- Observability: "A unified view to trace, debug and monitor agent performance in production."
- Payments: "A fully managed service that lets AI agents make and accept payments."
- Evaluations: "A purpose-built evaluation service for automated, consistent, and data-driven agent assessment."
- Optimization: "A continuous improvement service that uses AI-generated recommendations, versioned configuration bundles, and A/B testing".
- Policy: "A capability that provides deterministic control to ensure agents operate within defined boundaries and business rules".
- Registry: "A centralized catalog for discovering and managing agents, MCP servers, tools, skills and custom resources across your organization."

## Prices (AgentCore pricing page, consumption rates, was this when checked on December 6, 2026)
- "consumption-based pricing with no upfront commitments or minimum fees"
- Runtime v2 CPU (arm): $0.1276 per vCPU-hour. x86: $0.1505.
- Runtime v2 Memory (arm): $0.0169 per GB-hour. x86: $0.0199.
- Short-Term Memory ingestion: $1.00 per GB.
- Gateway API invocations: $0.005 per 1,000 invocations.
- Identity: "available at no additional charge to customers when they use it through either AgentCore Runtime or AgentCore Gateway".
- Claude's per-token price: Amazon's Bedrock pricing page, aws.amazon.com/bedrock/pricing
- Free tier: the pricing page says "New AWS customers receive up to $200 in Free Tier credits." The AWS Free Tier page lists AgentCore as "Paid plan exclusive".
```

### 3. cleanup-checklist.md
```
# AgentCore clean-up checklist (AgentCore CLI @aws/agentcore 1.6.0, checked 2026-12-06)

## Before you deploy
- [ ] A test account, not your company's main one.
- [ ] An AWS Budgets alarm that emails you when spending passes a number you pick (docs.aws.amazon.com/cost-management/latest/userguide/budgets-create.html).
- [ ] No keys in a chat, a repo or a file you might share. agentcore/.env.local holds local secrets: never commit it.

## When you've finished testing (run from inside MyAgent)
- [ ] agentcore remove all --yes        (empties your setup file: deletes nothing in AWS yet)
- [ ] agentcore deploy --yes            (this is the step that deletes what's deployed)
- [ ] agentcore status                  (nothing should be listed as deployed)

## Then look, in your browser
- [ ] Amazon Bedrock AgentCore: no agent runtime and no memory left from MyAgent, in the region you used.
- [ ] CloudWatch: log groups the agent wrote. The docs don't say these are removed; delete them if you don't need them.
- [ ] CloudFormation: the CDK bootstrap stack (usually CDKToolkit) stays for later deploys. Leave it if you'll deploy again.
- [ ] Billing: check your bill the next day for anything still running.

Sources: docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-get-started-cli.html (Clean up); aws.amazon.com/bedrock/agentcore/pricing
```
