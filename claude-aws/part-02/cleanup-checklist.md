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
