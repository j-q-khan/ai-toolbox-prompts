# Claude build prompt: Claude Code with Bedrock: The AWS Setup, Step by Step

Part 4 of the Claude Code with Other Models series. Copy everything below the line into Claude Code.

What it builds: the env block for your user settings file that points Claude Code at Amazon Bedrock (Bedrock on, your region, and fixed model versions), merged into the file only after you say yes, with a backup first.
What you need: Claude Code installed and working (Claude Code for Beginners Part 2: https://youtu.be/5yBX_yAKP7o), an Amazon cloud account with Anthropic's models switched on in Amazon Bedrock, and a way to sign in (single sign-on or aws login).
Safety: it changes one file, your user settings file, and nothing else; it never writes or prints a key, secret or token; it installs and runs nothing.
Use this while Claude Code still runs on your usual sign-in, before you switch. Paste it into Claude Code. It shows you the Bedrock block for your user settings file, merges it in only after your yes, and changes nothing else. Written from Anthropic's docs, checked 2026-12-06. Nothing here was run for the video.

---

Goal: point Claude Code at Amazon Bedrock by adding the Bedrock values and fixed model versions to the env block of my user settings file.
Steps, in order:
1. Find my user settings file: ~/.claude/settings.json on a Mac or Linux, %USERPROFILE%\.claude\settings.json on Windows. Tell me the full path and whether it exists.
2. Ask me for two things and wait: my AWS region (for example us-east-1), and the inference profile IDs I want for the main model, Opus, Sonnet and Haiku. Tell me I can list mine with: aws bedrock list-inference-profiles --region MY_REGION. If I don't give IDs, use Anthropic's example IDs below and say they are examples I must check.
3. If the file exists, show me its current env block, if any. If it already sets CLAUDE_CODE_USE_BEDROCK, AWS_REGION, ANTHROPIC_MODEL, ANTHROPIC_DEFAULT_OPUS_MODEL, ANTHROPIC_DEFAULT_SONNET_MODEL, ANTHROPIC_DEFAULT_HAIKU_MODEL, ANTHROPIC_BASE_URL, ANTHROPIC_AUTH_TOKEN or ANTHROPIC_API_KEY, list those variable names and stop: I'll decide what to remove. Never print the value of any key, token or secret you find; show only the names.
4. Show me the exact file you plan to write, with these values in the env block and everything else unchanged, and wait for my yes:
   "CLAUDE_CODE_USE_BEDROCK": "1"
   "AWS_REGION": "us-east-1"
   "ANTHROPIC_MODEL": "us.anthropic.claude-sonnet-4-6"
   "ANTHROPIC_DEFAULT_OPUS_MODEL": "us.anthropic.claude-opus-4-8"
   "ANTHROPIC_DEFAULT_SONNET_MODEL": "us.anthropic.claude-sonnet-4-6"
   "ANTHROPIC_DEFAULT_HAIKU_MODEL": "us.anthropic.claude-haiku-4-5-20251001-v1:0"
   (with my region and IDs in place of these examples)
5. After my yes, save a copy of the old file next to it as settings.json.bak, write the new file, and check it still parses as JSON.
6. Tell me the next steps: switch on an Anthropic model once in Amazon Bedrock (Model catalog, use case form); sign in with aws sso login --profile=MY_PROFILE (then set AWS_PROFILE) or aws login (AWS CLI 2.32.0 or later); quit Claude Code and start it again; type /status and check the region.
7. Tell me how to undo it: delete those lines from the env block (or restore settings.json.bak), restart Claude Code, and check /status again.
Safety: change nothing but that one file. Never write an access key, secret, session token or Bedrock API key into any file. Don't touch any code folder's .claude/settings.json, don't install anything, don't run aws or any network command, and don't commit anything.
Output: the file you wrote, with the backup's path, and the three things I do next.
