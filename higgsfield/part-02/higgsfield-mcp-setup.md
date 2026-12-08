# Higgsfield in Claude: every step in Higgsfield's own words
# Checked 2026-12-08 on Higgsfield's own pages. Nothing was signed up for, installed, run or generated for this sheet.
# Higgsfield's and Claude's screens change; check them on the day.
# To keep a copy: paste into Notepad (or TextEdit, Format, Make Plain Text) and save as higgsfield-mcp-setup.md

## Before you start
- An active paid Higgsfield plan. Higgsfield's help: "An active paid subscription is required."
- The free plan, in Higgsfield's pricing page's words: "limited access to selected AI models, no monthly credits, and one generation at a time."
- Cheapest paid plan when checked (2026-12-08, monthly billing; prices change): Starter, $19/mo, 270 credits. https://higgsfield.ai/pricing.md
- Claude on the web (claude.ai) or the Claude desktop app.
- Higgsfield's Terms: you must be at least 18 years old.

## The server link (official, made by Higgsfield; no key needed)
https://mcp.higgsfield.ai/mcp

## Connect in Claude (Help Center: How do I connect Higgsfield to Claude, ChatGPT, or another AI agent?)
1. "Open claude.ai or Claude Desktop and go to Settings → Connectors."
2. "Click Add custom connector."
3. "Name it Higgsfield and paste the MCP server URL: https://mcp.higgsfield.ai/mcp"
4. "Click Connect: a Higgsfield authorization window opens."
5. "Sign in to your Higgsfield account and authorize. If you're already logged in on higgsfield.ai, this step is automatic."
6. "Return to Claude: the Higgsfield connector appears in your active connectors list."
Note: these are Higgsfield's words for Claude's menus. If Claude's own menus read differently on your day, follow Claude's help.
Source: https://higgsfield.ai/creator-hub/help-center/integrations/how-do-i-connect-higgsfield-to-ai-agent

## Check it works
- "Start a new conversation and ask "What is my Higgsfield credit balance?""
- "If it responds without calling any tools, check your connectors or plugins list and reconnect."

## Before you spend credits
- Higgsfield's help, "Approve before spending": "Before generating anything, tell me the credit cost and wait for my confirmation."
- Credits per video are not published. Cost "varies based on model type, duration, and resolution" (pricing page).
- "Unlimited access and free generations apply only on higgsfield.ai, so anything generated through MCP, CLI, Canvas, Supercomputer, or other automated tools deducts credits at standard rates."
  https://higgsfield.ai/creator-hub/help-center/integrations/what-is-higgsfield-mcp
- Business help suggests a budget: "Keep the total for this task within [X] credits."
  https://higgsfield.ai/enterprise-help-center/platform/integrations

## Where your clips go
- "All generations from connected agents land in your Assets at higgsfield.ai, exactly like generations made on the web, tagged with the MCP source so you can filter by it."

## People
- Higgsfield's help: "you may not upload or use an image of another person without that person's permission".
  https://higgsfield.ai/creator-hub/help-center/account/who-owns-my-generations-and-can-i-use-them-commercially

## Ownership (Terms of Use, "Last updated: October 23, 2026")
- "Company does not claim ownership of any of your Inputs or Outputs, nor does it restrict your commercial use of Outputs."
- You give Higgsfield a licence (section 4.3), and your content, inputs and outputs may be used to train its models (section 4.4). Read the terms yourself: https://higgsfield.ai/terms-of-use-agreement

## Claude Code: Higgsfield's own route (the CLI and skills, not the connector)
# Copied from Higgsfield's help page as written there. Not run for this sheet.
# Higgsfield's help says Claude Code installs these itself when you send it the message below.
# The CLI is open source under the MIT licence: https://github.com/higgsfield-ai/cli
# Its README calls the command higgsfield (some older screens show hf).
Message to paste into Claude Code, from the help page:
"Set up Higgsfield for me so I can generate images and videos from here.
1. Install the CLI: run npm i -g @higgsfield/cli .
2. Authenticate: run higgsfield auth login and complete the sign-in in the browser it opens.
3. Install the companion skills: run npx skills add higgsfield-ai/skills .
Once that's done, let me know when it's ready."

## Community servers (not made by Higgsfield)
- Servers on GitHub by individual developers are not Higgsfield's, and none we checked says "official".
- One, by the GitHub user jfikrat (jfikrat/higgsfield-mcp), signs in with your browser's session cookies; another, by the GitHub user geopopos (geopopos/higgsfield_ai_mcp), asks for a developer key.
- The official server above needs no key. Use only the link from Higgsfield's own help page.
