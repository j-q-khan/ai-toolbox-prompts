# Agent Orchestration, Part 12: Agent Observability

Files for the video "Agent Observability: See What Your Agents Did and What It Cost" (The AI Toolbox).

- `settings.json`: an example user settings file that turns on Claude Code's OpenTelemetry traces, metrics and events. It belongs in `.claude/settings.json` **inside your home folder** (`~/.claude/settings.json`). If that file already exists, merge the `env` block into it. Example, not run.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It drafts the same settings for your setup and saves them only after you say yes. It starts no agent, collector or tracing tool.

## Why the home folder, not the project (Claude Code docs, "Monitoring", checked 2026-12-15)

"Claude Code ignores the OpenTelemetry exporter variables in a repository's `.claude/settings.json` and `.claude/settings.local.json`, so a repository can't use them to turn telemetry on, choose where it goes, or capture content." Set them "in managed settings, or have each developer set them in their shell or `~/.claude/settings.json`". So a repo you clone can't switch telemetry on for you.

## What each row does

| Row | What it does |
|---|---|
| `CLAUDE_CODE_ENABLE_TELEMETRY` `"1"` | Turns on telemetry (required for everything below). |
| `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA` `"1"` | Turns on traces. "Tracing is off by default"; traces are beta. |
| `OTEL_TRACES_EXPORTER` `"otlp"` | Sends spans out in OpenTelemetry's protocol (OTLP). Other values: `console`, `none`. |
| `OTEL_METRICS_EXPORTER` `"otlp"` | Sends metrics, such as `claude_code.token.usage` and `claude_code.cost.usage`. |
| `OTEL_LOGS_EXPORTER` `"otlp"` | Sends events, such as `claude_code.api_request` with its `cost_usd` ("Estimated cost in USD"). |
| `OTEL_EXPORTER_OTLP_PROTOCOL` `"grpc"` | The protocol your collector or tool expects (`grpc`, `http/json` or `http/protobuf`). Check its docs. |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | A placeholder: `http://localhost:4317` is a local OpenTelemetry Collector's usual gRPC port. Put your own collector or tool's address here. |
| `OTEL_LOG_TOOL_DETAILS` `"1"` | Adds tool details: Bash commands, file paths, MCP server and tool names, skill names and tool input. Without it, user-defined agent names are "replaced with `"custom"`". |

**Privacy:** `OTEL_LOG_TOOL_DETAILS=1` puts your shell commands and file paths in the trace, and they go wherever the endpoint points. Keep it on your own machine and your own collector. "Spans redact user prompt text, tool input details, and tool content by default." This file leaves `OTEL_LOG_USER_PROMPTS` and `OTEL_LOG_TOOL_CONTENT` off. If your tool needs a login header, set `OTEL_EXPORTER_OTLP_HEADERS` in your shell; never put a token in this file.

To try it with no tracing tool, set `OTEL_TRACES_EXPORTER` to `console` instead.

## What a trace looks like in Claude Code

A trace is "the path of a request through your application", and "a span represents a unit of work or operation" (OpenTelemetry docs). In Claude Code, "a user prompt that starts a turn opens a `claude_code.interaction` root span. API calls, tool calls, and hook executions are recorded as that span's children." When the Agent tool starts a subagent, "the subagent's API and tool spans nest under the parent's `claude_code.tool` span".

```text
claude_code.interaction
├── claude_code.llm_request
├── claude_code.hook                    (requires detailed beta tracing)
└── claude_code.tool
    ├── claude_code.tool.blocked_on_user
    ├── claude_code.tool.execution
    └── (Agent tool) subagent claude_code.llm_request / claude_code.tool spans
```

Each `claude_code.llm_request` span carries `input_tokens`, `output_tokens`, `cache_read_tokens` and `cache_creation_tokens`. Subagent spans carry `agent_id` and `parent_agent_id`.

## The cost is an estimate

"Cost metrics are approximations." Claude Code "computes every cost figure it shows developers at list price, so if your organization pays contracted rates, the figures in `/usage`, the status line, and OpenTelemetry don't match your bill" (the `modelPricing` setting can fix that for an organization). For your real bill, check your billing page. On a Pro, Max, Ultra, Team or Enterprise plan, `/usage` shows "recent usage attributed to skills, subagents, plugins, and individual MCP servers, each shown as a percentage of the total", with no setup.

More agents cost more tokens: Anthropic (maker of Claude) wrote on 13 June 2025 that "multi-agent systems use about 15× more tokens than chats".

## The standard is still moving

OpenTelemetry's GenAI conventions now live in their own repo, `open-telemetry/semantic-conventions-genai` (Apache-2.0). The agent spans page (`invoke_agent`, `execute_tool`, `create_agent`, `plan`) says "**Status**: Development", so names can change and tools may label the same spans differently.

## Left out of the video

- Metrics vs events vs traces, and the full list of each (see the Monitoring page).
- `TRACEPARENT`: Bash and PowerShell subprocesses inherit it, and Agent SDK and `claude -p` runs read it, so your own spans can join Claude Code's trace.
- Detailed beta tracing (`ENABLE_BETA_TRACING_DETAILED`), which the docs say is "only for debugging, not in production".
- How to stand up a collector or a tracing tool: follow that tool's own docs.

## Five open-source tracing tools (licences checked 2026-12-15 with the GitHub API; none archived; none installed or run)

Check each before installing: who makes it, its licence, and what its install step runs. None of them is made by Anthropic. Self-hosting runs their servers on your machine, so read the compose file first.

- **OpenTelemetry Collector** (the OpenTelemetry project; Apache-2.0): "a vendor-agnostic implementation on how to receive, process and export telemetry data". It sits between Claude Code and your tracing tool. Install: signed release binaries from its releases page (the README shows how to verify them with Cosign). https://github.com/open-telemetry/opentelemetry-collector
- **Langfuse** (ClickHouse, a database company: "Since January 2026 we're part of ClickHouse"; MIT except the `ee` folders): an "open source AI engineering platform" for "agent evals and observability", built on OpenTelemetry. Self-host: `git clone` then `docker compose up`. Latest release v4.99.0, 15 December 2026. https://github.com/langfuse/langfuse
- **OpenLLMetry** (Traceloop, whose GitHub page says "from ServiceNow"; Apache-2.0): "Open-source observability for your GenAI or LLM application, based on OpenTelemetry". Install: `pip install traceloop-sdk`. https://github.com/traceloop/openllmetry
- **OpenLIT** (the OpenLIT project; Apache-2.0): "OpenTelemetry-native AI agent & LLM observability" with cost monitoring, and a view of coding-agent sessions. Install: `pip install openlit` or `npm install openlit`; self-host with `docker compose up -d`. **Its CLI install pipes a remote script into `sh`** (`curl … | sh`): read that script first, or use the package install. https://github.com/openlit/openlit
- **Opik** (Comet, a machine-learning tools company; Apache-2.0): "LLM observability and evaluation platform for AI agent tracing". Install: `pip install opik`; self-host with `git clone` and its `./opik.sh` script (read it first). https://github.com/comet-ml/opik

**Not open source:** Arize Phoenix (Arize AI) is licensed under "the Elastic License 2.0 (ELv2)", which is source-available: you can see the code, but the licence limits how you use it (for example, offering it to others as a managed service). Its README calls it "open-source"; by the usual definition it isn't. https://github.com/Arize-ai/phoenix

Written from these sources, checked 2026-12-15:
- Claude Code docs, Monitoring: https://code.claude.com/docs/en/monitoring-usage
- Claude Code docs, Manage costs effectively: https://code.claude.com/docs/en/costs
- OpenTelemetry docs, Traces: https://opentelemetry.io/docs/concepts/signals/traces/
- OpenTelemetry GenAI agent spans: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-agent-spans.md
- Anthropic, How we built our multi-agent research system (13 June 2025): https://www.anthropic.com/engineering/multi-agent-research-system
- The repos' READMEs and licences, above.

The mug shop, its agents, `notes/blue-mug-2025.md` and the drawn trace are our example, not output from any tool; no prices are shown. Nothing here says any tool was used in production, or that tracing makes agents reliable. For your first subagent, see our Claude Agents video: https://youtu.be/ftv2jAhIZHs

Nothing here was run for the video. Not affiliated with Anthropic, the OpenTelemetry project, ClickHouse, Arize AI, Traceloop, ServiceNow, Comet or the OpenLIT project.
