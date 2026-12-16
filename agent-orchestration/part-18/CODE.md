# Full code: 5 Open-Source Repos for Agent Memory, Routing and Checks

This video's file, our own: the settings that turn off the default usage data of three of the five repos, written from each one's own docs and code (checked 2026-12-15; not run). Example from "5 Open-Source Repos for Agent Memory, Routing and Checks". Set the Mem0 and Harbor lines in the environment of the shell that runs your app or `harbor run` (neither loads a `.env` file by itself); for a self-hosted Langfuse, put its line in the `.env` file beside its `docker-compose.yml`. Each repo's install line, what it runs and a mug-shop starter are in `guide/agent-orchestration-github/part-18/README.md`.

### telemetry-off.env
```
# Example: turn off default usage data (checked 2026-12-15; not run)
# Mem0: telemetry is on unless this is set to something other than true, 1 or yes
MEM0_TELEMETRY=false
# Harbor: usage stats are on by default
HARBOR_TELEMETRY=off
# Langfuse, self-hosted only: basic usage statistics are on by default
TELEMETRY_ENABLED=false
```
