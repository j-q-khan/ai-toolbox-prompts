# Full code: Claude Managed Agents: What They Are, How to Start One, and What It Costs



### managed-agent-quickstart.md
```
# Claude Managed Agents: quickstart, written from the docs (checked 2026-12-15)
# Save it: copy this text from the link in the description.
# Windows: paste into Notepad, Save as, set the box called Save as type to All files, name it managed-agent-quickstart.md
# Mac: paste into TextEdit, choose Format, Make Plain Text, then save it as managed-agent-quickstart.md
# Every step, price and request comes from Anthropic's own pages, read on 2026-12-15:
#   Overview:   https://platform.claude.com/docs/en/managed-agents/overview
#   Quickstart: https://platform.claude.com/docs/en/managed-agents/quickstart
#   Budgets:    https://platform.claude.com/docs/en/managed-agents/budgets
#   Pricing:    https://platform.claude.com/docs/en/about-claude/pricing
# WRITTEN FROM THE DOCS, NOT RUN. Nothing here was tried for the video.
# It's a beta: if a line here doesn't match the page, the page wins.

## What it is (the docs' words)
- "Pre-built, configurable agent harness that runs in managed infrastructure.
  Best for long-running tasks and asynchronous work."
- Four pieces:
  - Agent: "The model, system prompt, tools, MCP servers, and skills"
    (create it once, reuse it in every session)
  - Environment: "an Anthropic-managed cloud sandbox, or a self-hosted sandbox
    on your own infrastructure"
  - Session: "A running agent instance within an environment, performing a
    specific task and generating outputs"
  - Events: "Messages exchanged between your application and the agent"

## What you need
1. A Claude API key from the Claude Console: platform.claude.com/keys/api-keys
2. The beta header on every request: anthropic-beta: managed-agents-2026-04-01
   (the docs: "The SDK sets the beta header automatically.")
3. Access: "enabled by default for all API accounts"
4. Credits: "The Claude API has no free tier or self-serve trial, and new
   accounts don't include free credits." Minimum purchase was $5 USD when checked.

## Quickest start: let Claude Code walk you through it
Type this in Claude Code. It's part of the /claude-api skill built into Claude Code
(Claude Code's skills page: "Walk through creating a new Managed Agent").

    /claude-api managed-agents-onboard

## What it costs on the Claude API (when checked, 2026-12-15)
| Charge          | Rate                                   |
|-----------------|----------------------------------------|
| Tokens          | the model's usual rates (pricing page) |
| Session runtime | $0.08 USD per session-hour             |
| Web search      | $10 USD per 1,000 searches             |

- Runtime counts only while a session is "running". Time spent "idle"
  (waiting for your next message or a tool confirmation) doesn't count.
- The pricing page's example: a 1-hour coding session on Claude Opus 5.5,
  50,000 input + 15,000 output tokens = $0.20 + $0.30 + $0.08 runtime = $0.58 USD.
- No Batch API discount for Managed Agents sessions.
- These are the Claude API rates. On cloud platforms, see the pricing page.

## The steps by hand (bash, from the quickstart's "API key" tabs)
WRITTEN FROM THE DOCS, NOT RUN. Each request below uses your API credits.
Placeholder key: replace sk-ant-... with your own key in your own terminal.
Never paste a real key into a file, a chat or a screenshot.

    export ANTHROPIC_API_KEY="sk-ant-..."

### 1. Create an agent (do this once)

    curl -sS --fail-with-body https://api.anthropic.com/v1/agents \
      -H "x-api-key: $ANTHROPIC_API_KEY" \
      -H "anthropic-version: 2026-10-21" \
      -H "anthropic-beta: managed-agents-2026-04-01" \
      -H "content-type: application/json" \
      -d '{
        "name": "Coding Assistant",
        "model": "claude-opus-5-5",
        "system": "You are a helpful coding assistant. Write clean, well-documented code.",
        "tools": [
          {
            "type": "agent_toolset_20260401",
            "configs": [
              {"name": "web_search", "enabled": false},
              {"name": "web_fetch", "enabled": false}
            ]
          }
        ]
      }'
    # Save the returned agent.id:   export AGENT_ID="the id it returned"

### 2. Create an environment (a cloud sandbox)

    curl -sS --fail-with-body https://api.anthropic.com/v1/environments \
      -H "x-api-key: $ANTHROPIC_API_KEY" \
      -H "anthropic-version: 2026-10-21" \
      -H "anthropic-beta: managed-agents-2026-04-01" \
      -H "content-type: application/json" \
      -d '{
        "name": "quickstart-env",
        "config": {
          "type": "cloud",
          "networking": {"type": "limited", "allow_package_managers": true}
        }
      }'
    # Save the returned environment.id:   export ENVIRONMENT_ID="the id it returned"
    # The docs' note: with "limited" networking and no allowed hosts listed, web search
    # and web fetch "return no pages or search results".

### 3. Start a session, with a spending cap (from the Session budgets page)

    curl -sS --fail-with-body https://api.anthropic.com/v1/sessions \
      -H "x-api-key: $ANTHROPIC_API_KEY" \
      -H "anthropic-version: 2026-10-21" \
      -H "anthropic-beta: managed-agents-2026-04-01" \
      -H "content-type: application/json" \
      -d '{
        "agent": "'"$AGENT_ID"'",
        "environment_id": "'"$ENVIRONMENT_ID"'",
        "budget": {
          "type": "limit",
          "max_list_cost": {"amount": "125", "currency": "USD"}
        }
      }'
    # The amount is whole US cents, as a string: "125" is $1.25 USD, "50" is 50 cents.
    # Decimal forms such as "25.00" are rejected. USD is the only currency.
    # At its budget the session "pauses and goes idle rather than terminating".
# The docs: the final cost "can land a fraction past the budget", so leave a margin.

### 4. Send a message and stream the reply

The docs: "This workflow needs more logic than a single shell command.
Use the Anthropic SDK to run it." See step 4 of the quickstart for the
Python, TypeScript and other examples.

## Managed Agents or the Agent SDK? (the docs' words)
"The difference is where they run: the SDK runs in a process you operate,
whereas Managed Agents runs in Anthropic's infrastructure."
  platform.claude.com/docs/en/managed-agents/migration

## Your data
"Sessions are stateful resources; transcripts persist until you delete them."
You can delete sessions and uploaded files through the API (overview page).
```
