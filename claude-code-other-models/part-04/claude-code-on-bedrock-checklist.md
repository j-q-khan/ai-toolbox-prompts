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
