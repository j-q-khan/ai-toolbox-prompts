# Full code: Agent Observability: See What Your Agents Did and What It Cost

This video's file, our own, written from Claude Code's "Monitoring" docs (checked 2026-12-15). It's a user settings file: it goes in `.claude/settings.json` inside your home folder (`~/.claude/settings.json`), never in a project's `.claude/settings.json`, which Claude Code ignores for these settings. JSON has no comments, so the example label is here: Example from "Agent Observability"; the endpoint is a placeholder for your own OpenTelemetry Collector or tracing tool; not run. If the file already exists, merge the `env` block into it. What each row does, and the privacy trade-off of `OTEL_LOG_TOOL_DETAILS`, are in `guide/agent-orchestration-github/part-12/README.md`.

### ~/.claude/settings.json
```
{
  "env": {
    "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
    "CLAUDE_CODE_ENHANCED_TELEMETRY_BETA": "1",
    "OTEL_TRACES_EXPORTER": "otlp",
    "OTEL_METRICS_EXPORTER": "otlp",
    "OTEL_LOGS_EXPORTER": "otlp",
    "OTEL_EXPORTER_OTLP_PROTOCOL": "grpc",
    "OTEL_EXPORTER_OTLP_ENDPOINT": "http://localhost:4317",
    "OTEL_LOG_TOOL_DETAILS": "1"
  }
}
```
