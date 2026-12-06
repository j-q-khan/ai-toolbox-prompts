# Claude Code with Bedrock: the files (Part 4)

This video's files, written from Anthropic's docs (checked 2026-12-06), not run. No key, secret, session token or account ID is in any of them, so there's no .gitignore line this time: your Amazon sign-in stays in Amazon's own tool, not in Claude Code's settings. The model IDs are Anthropic's examples; swap in the ones aws bedrock list-inference-profiles lists for your account.

### 1. bedrock-settings-env-block.json
```json
{
  "env": {
    "CLAUDE_CODE_USE_BEDROCK": "1",
    "AWS_REGION": "us-east-1",
    "ANTHROPIC_MODEL": "us.anthropic.claude-sonnet-4-6",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "us.anthropic.claude-opus-4-8",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "us.anthropic.claude-sonnet-4-6",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "us.anthropic.claude-haiku-4-5-20251001-v1:0"
  }
}
```

### 2. bedrock-permissions-policy.json
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowModelAndInferenceProfileAccess",
      "Effect": "Allow",
      "Action": [
        "bedrock:InvokeModel",
        "bedrock:InvokeModelWithResponseStream",
        "bedrock:ListInferenceProfiles",
        "bedrock:GetInferenceProfile"
      ],
      "Resource": [
        "arn:aws:bedrock:*:*:inference-profile/*",
        "arn:aws:bedrock:*:*:application-inference-profile/*",
        "arn:aws:bedrock:*:*:foundation-model/*"
      ]
    },
    {
      "Sid": "AllowMarketplaceSubscription",
      "Effect": "Allow",
      "Action": [
        "aws-marketplace:ViewSubscriptions",
        "aws-marketplace:Subscribe"
      ],
      "Resource": "*",
      "Condition": {
        "StringEquals": {
          "aws:CalledViaLast": "bedrock.amazonaws.com"
        }
      }
    }
  ]
}
```

### 3. bedrock-and-google-lines.txt
```text
# Claude Code on Amazon Bedrock and Google Cloud's Agent Platform: the lines from Anthropic's docs (checked 2026-12-06).
# Mac Terminal shown. On Windows, the wizard (claude, then 3rd-party platform) writes the same values for you,
# or put them in the env block of %USERPROFILE%\.claude\settings.json (see bedrock-settings-env-block.json).

# --- Amazon Bedrock: sign in (pick one) ---
# Single sign-on: replace your-profile-name with your AWS profile's name.
# No profile yet? Create one first with: aws configure sso
aws sso login --profile=your-profile-name
export AWS_PROFILE=your-profile-name

# No single sign-on: AWS CLI 2.32.0 or later; the session lasts up to 12 hours.
aws login

# --- Amazon Bedrock: the wizard ---
# Run claude, choose 3rd-party platform, then Amazon Bedrock.
# Already signed in? Type /setup-bedrock in full (the command menu hides it until CLAUDE_CODE_USE_BEDROCK=1 is set).

# --- Amazon Bedrock: by hand ---
export CLAUDE_CODE_USE_BEDROCK=1
export AWS_REGION=us-east-1

# List the inference profiles your account can use, then copy their IDs into your model lines.
aws bedrock list-inference-profiles --region us-east-1

# Check inside Claude Code: type /status and look for your region.
# Error "on-demand throughput isn't supported": use the inference profile ID (us.anthropic...), not the bare model ID.

# --- Google Cloud's Agent Platform (formerly Vertex AI) ---
# Replace YOUR-PROJECT-ID with your Google Cloud project ID. Then request Claude in Model Garden (approval may take 24-48 hours).
gcloud config set project YOUR-PROJECT-ID
gcloud services enable aiplatform.googleapis.com

export CLAUDE_CODE_USE_VERTEX=1
export CLOUD_ML_REGION=global
export ANTHROPIC_VERTEX_PROJECT_ID=YOUR-PROJECT-ID

# Or: claude, then 3rd-party platform, then Google Vertex AI (reopen later with /setup-vertex).
# Check inside Claude Code: /status, the API provider line shows Google Vertex AI.
```

### 4. claude-code-on-bedrock-checklist.md
```markdown
# Claude Code on Amazon Bedrock: checklist (facts checked 2026-12-06)

To keep a copy of any file here: paste it into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## Before you start
- [ ] Claude Code installed (Claude Code for Beginners Part 2: https://youtu.be/5yBX_yAKP7o).
- [ ] An Amazon cloud account with Bedrock, and permission to call the models (bedrock-permissions-policy.json, for whoever runs the account).
- [ ] Anthropic's docs suggest a dedicated AWS account for Claude Code, to simplify cost tracking and access control.
- [ ] The bill: Claude on Bedrock is billed through AWS Marketplace, on your AWS bill, not by a Claude plan. Prices: aws.amazon.com/bedrock/pricing

## Switch on the models (once per account)
- [ ] In Amazon Bedrock, open the Model catalog, pick an Anthropic model and submit the use case form. "Access is granted immediately after submission."

## Sign your terminal in
- [ ] Single sign-on: no profile yet? Create one with aws configure sso. Then aws sso login --profile=your-profile-name, and set AWS_PROFILE to that name.
- [ ] No single sign-on: aws login (AWS CLI 2.32.0 or later; up to 12 hours).
- [ ] Skip pasting an access key and secret into a file: AWS warns against an IAM user's access keys when you work with real data.

## The wizard
- [ ] Run claude, choose 3rd-party platform, then Amazon Bedrock. Already signed in? Type /setup-bedrock in full.
- [ ] Pick how you sign in, then your region. Let it pin your models: "if you don't pin a primary model, you're billed at the Opus rate."
- [ ] It saves to the env block of your user settings file (~/.claude/settings.json; %USERPROFILE%\.claude\settings.json on Windows).
- [ ] Type /status inside Claude Code and check the region.

## By hand, for a team
- [ ] Copy bedrock-settings-env-block.json into the env block of your user settings file, keeping the rest of the file. Signing in with a named profile? Add "AWS_PROFILE": "your-profile-name" to the same env block.
- [ ] Swap the example model IDs for the ones aws bedrock list-inference-profiles --region YOUR_REGION lists for your account.
- [ ] A value in a settings file beats the same one set in the terminal.
- [ ] On Bedrock, /logout is unavailable and the WebSearch tool is not available.
- [ ] Error "on-demand throughput isn't supported": use the inference profile ID, not the bare model ID.

## Google Cloud's Agent Platform (formerly Vertex AI)
- [ ] Enable the API (gcloud services enable aiplatform.googleapis.com) and request Claude in Model Garden. Approval "may take 24-48 hours".
- [ ] Run claude, choose 3rd-party platform, then Google Vertex AI, or set the three variables in bedrock-and-google-lines.txt. /setup-vertex reopens the wizard.
- [ ] /status: the API provider line shows Google Vertex AI. Prices: cloud.google.com/vertex-ai/generative-ai/pricing

## Switch back to Claude
- [ ] Delete the Bedrock (or Google) lines from the env block of your user settings file.
- [ ] Start Claude Code again and type /status: the Bedrock region is gone.

Sources: code.claude.com/docs/en/amazon-bedrock ; code.claude.com/docs/en/google-vertex-ai ; code.claude.com/docs/en/data-usage ; code.claude.com/docs/en/legal-and-compliance ; docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-5.html
```
