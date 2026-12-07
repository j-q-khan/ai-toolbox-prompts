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
