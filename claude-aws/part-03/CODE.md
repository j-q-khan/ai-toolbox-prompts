# Full code: AWS MCP Servers with Claude: Let Claude Read Your AWS Account Safely

Written for this video from AWS's Agent Toolkit docs, the MCP Proxy for AWS README, the awslabs/mcp READMEs and Anthropic's Claude Code MCP docs, checked 2026-12-06. Commands are the docs' own, combined where marked; nothing here was run. Use a test account with a budget alarm.

### 1. aws-knowledge-mcp-config.json: Claude Code reads it as .mcp.json at the top of a test folder (save as .mcp.json; Notepad: Save as type, All files), or add the same server with the line in block 3
```
{
  "mcpServers": {
    "aws-knowledge": {
      "type": "http",
      "url": "https://knowledge-mcp.global.api.aws"
    }
  }
}
```

### 2. read-only-setup.md
```
# AWS MCP servers with Claude, look-only (checked 2026-12-06)
# Sources: docs.aws.amazon.com/agent-toolkit/latest/userguide/getting-started-aws-mcp-server.html,
# github.com/aws/mcp-proxy-for-aws, github.com/awslabs/mcp. Nothing here was run.
# Test account only. Set an AWS Budgets alarm first. Never paste keys into a chat or a repo.

## You need
- Claude Code.
- uv (it provides uvx): docs.astral.sh/uv
- The AWS CLI 2.32.0 or later. You sign it in to a TEST account as the look-only user in step 2, never as an admin.

## 1. The Knowledge server first (no AWS account, no sign-in, "subject to rate limits")
claude mcp add --transport http aws-knowledge https://knowledge-mcp.global.api.aws
claude mcp list
# Example output (not run): aws-knowledge: https://knowledge-mcp.global.api.aws (HTTP) - ✔ Connected
# Then ask Claude: What AWS Regions are available?

## 2. A look-only login (lock 1: IAM, enforced by AWS on every call)
- In your browser, in the test account, make an IAM user or role for Claude only. Never use an admin user or role here.
- Attach the AWS managed policy ReadOnlyAccess.
  AWS: "the ReadOnlyAccess AWS managed policy provides read-only access to all AWS services and resources"
- Optional, from AWS's policy examples: also deny deletes when the call comes through the AWS MCP Server:
  {"Sid": "DenyDeleteWhenAccessedViaMCP", "Effect": "Deny",
   "Action": ["s3:DeleteObject", "s3:DeleteBucket"], "Resource": "*",
   "Condition": {"StringEquals": {"aws:CalledViaAWSMCP": "aws-mcp.amazonaws.com"}}}
- aws login needs one more AWS managed policy on that user or role: SignInLocalDevelopmentAccess (it allows the sign-in only).
  AWS CLI guide: "Attach the SignInLocalDevelopmentAccess managed policy to your IAM user, role, or group."
- Sign it in under its own profile, with the sign-in your account uses:
  aws login --profile mcp-look-only
  aws sso login --profile mcp-look-only
  aws login lets you "select from your active console sessions": pick the look-only user's session, never your admin's.
- Check it:
  aws sts get-caller-identity --profile mcp-look-only
  The Arn it prints must name the look-only user or role. If it names an admin, stop, run aws logout --profile mcp-look-only and sign in again.

## 3. The managed AWS MCP Server, look-only (lock 2: the proxy's --read-only switch hides tools)
# Read-only mode needs the SigV4 path (AWS's decision guide). Endpoint Regions: us-east-1, us-west-2,
# ap-southeast-1, ap-southeast-2, ap-northeast-1, eu-central-1, eu-west-1, eu-west-2.
# Written from the docs, not run: AWS's SigV4 server line, the proxy README's --read-only and --profile,
# and Claude Code's "claude mcp add (name) -- (command)" form, put together for this video.
claude mcp add aws-mcp -- uvx mcp-proxy-for-aws-cli@latest https://aws-mcp.us-east-1.api.aws/mcp --read-only --profile mcp-look-only --metadata AWS_REGION=YOUR_REGION
# The same with AWS's own add-json form (macOS, Linux or Git Bash; the two flags added):
claude mcp add-json aws-mcp '{"type":"stdio","command":"uvx","args":["mcp-proxy-for-aws-cli@latest","https://aws-mcp.us-east-1.api.aws/mcp","--read-only","--profile","mcp-look-only","--metadata","AWS_REGION=YOUR_REGION"],"env":{}}'
# Without --profile the proxy signs with your DEFAULT login, which may be an admin one.
# --read-only only hides tools. The IAM policy in step 2 is the lock AWS enforces.
# In Claude, type /mcp to see which tools the switch left on.

## 4. Remove the Knowledge server
# AWS: "remove the older servers from your MCP client configuration to avoid tool conflicts that can confuse AI agents"
claude mcp remove aws-knowledge

## 5. The warnings, quoted (awslabs/mcp, AWS API MCP Server README, a superseded server, same AWS repo)
- "some AWS read only operations can still return AWS credentials or sensitive information"
- "Do not connect this MCP server to data sources with untrusted data (e.g., CloudWatch logs containing raw user data, user-generated content in databases, etc.)"
- "NOT designed for multi-tenant environments"

## 6. Watch what it does: CloudTrail Event history
- On by default; the past 90 days of management events, per Region; "no CloudTrail charges for viewing".
- Open CloudTrail, Event history. The default filter is "Read-only: false": clear it with the X on its right.
- Filter by User name (your look-only user or role session), and pick the Region you used.
- Event history shows management events only, not data events (such as S3 object reads).

## 7. When you're done
claude mcp remove aws-mcp
- In your browser: delete the look-only user or role, or its access keys, from the test account.
- Check your bill the next day.
```

### 3. Add the Knowledge server in Claude Code (any terminal; from Anthropic's Claude Code MCP docs and the Knowledge server README)
```
claude mcp add --transport http aws-knowledge https://knowledge-mcp.global.api.aws
claude mcp list
```

### 4. Your account, look-only, in Claude Code (sign the look-only profile in first; replace YOUR_REGION, for example us-west-2; the add line is written from the docs, not run)
```
aws login --profile mcp-look-only
aws sts get-caller-identity --profile mcp-look-only
# The Arn must name the look-only user or role, never an admin.
claude mcp add aws-mcp -- uvx mcp-proxy-for-aws-cli@latest https://aws-mcp.us-east-1.api.aws/mcp --read-only --profile mcp-look-only --metadata AWS_REGION=YOUR_REGION
claude mcp remove aws-knowledge
claude mcp list
```
