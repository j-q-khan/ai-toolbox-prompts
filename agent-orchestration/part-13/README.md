# Agent Orchestration, Part 13: A2A vs MCP

Files for the video "A2A vs MCP: The A2A Protocol Explained" (The AI Toolbox).

- `agent-card.json`: an example A2A Agent Card for an invented clay supplier's stock agent, written from the A2A specification (latest released version 1.0.0). It has every field v1.0 marks as required, plus `provider` and one skill's `examples`. The domain `clay-supplier.example` is a reserved example name. Example, not run.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It sorts your agents' connections into MCP and A2A and drafts one Agent Card for you, saving it only after you say yes. It starts no agent, server or SDK.

## The difference, in the A2A site's own words (checked 2026-12-15)

"MCP connects an agent to tools, APIs, and data. A2A connects it to other agents. Use both." The docs page "A2A and MCP: Detailed Comparison" puts it as direction: "MCP is vertical. It deepens a single agent." "A2A is horizontal. It connects agents across that boundary. The other agent may belong to another team, another department, or a partner organization."

- A **tool** (MCP's side) is one of the "primitives with well-defined, structured inputs and outputs", such as "a calculator, a database query API, or a weather lookup service".
- An **agent** (A2A's side) can "reason, plan, and use multiple tools", and they "keep state over longer interactions".
- A2A agents are "opaque": they can work together "without needing to share internal memory, tools, or proprietary logic".

So if all your agents sit inside one app (for example, subagents that Claude Code starts), you may not need A2A at all. Reach for it when the other agent is run by someone else.

## What each field of the card does

| Field | What it's for (A2A spec, `specification/a2a.proto`) |
|---|---|
| `name`, `description` | Required. A human-readable name, and what the agent is for. |
| `supportedInterfaces` | Required. Where to send work: `url`, `protocolBinding` (`JSONRPC`, `GRPC` or `HTTP+JSON`) and `protocolVersion` (`"1.0"`). The first entry is preferred. |
| `provider` | Optional. Who runs the agent: `organization` and `url`. |
| `version` | Required. The agent's own version, not the protocol's. |
| `capabilities` | Required. For example whether it streams updates or sends push notifications. |
| `defaultInputModes`, `defaultOutputModes` | Required. Media types it takes and gives, such as `text/plain`. |
| `skills` | Required. What it can do: each skill needs `id`, `name`, `description` and `tags`; `examples` is optional. |

Where it goes: the spec says clients can find a card at `https://{server_domain}/.well-known/agent-card.json`, or through registries or direct configuration. Never put an API key or other secret in a card: it's meant to be public. The spec also allows signed cards and an extended card shown only after login (not covered in the video).

## How a request works

The client agent sends a message. The spec's Send Message operation: "Clients send a message to an agent and receive either a task that tracks the processing or a direct response message." A task is "the fundamental unit of work managed by A2A, identified by a unique ID", and it moves through set states (for example working, completed, failed). Results come back as artifacts made of parts.

Inside, the other agent may use MCP to reach its own tools (the A2A docs' auto repair shop example does this), but A2A doesn't require it, and the client never sees those tools.

## Who looks after A2A

- Google launched A2A on 9 April 2025 ("A2A is an open protocol that complements Anthropic's Model Context Protocol (MCP)").
- It became a Linux Foundation project on 23 June 2025.
- On 17 August 2026 it joined the Agentic AI Foundation (AAIF), a Linux Foundation group that also hosts MCP, goose and AGENTS.md, "as a hosted project". That post says "A2A v1.0, the first stable specification, shipped in March 2026."
- MCP was open-sourced by Anthropic on 25 November 2024. Its spec page shows "Version 2026-07-28 (latest)".

More agents cost more tokens: every agent you ask runs its own model. Anthropic (maker of Claude) wrote on 13 June 2025 that its multi-agent research system used "about 15× more tokens than chats"; that figure is for that system, not for A2A.

## Left out of the video

- The three bindings (JSON-RPC, gRPC, HTTP+JSON), streaming and push notifications.
- Signed Agent Cards and the extended card.
- Task states, artifacts and parts in detail.
- Exposing an A2A agent's skills as MCP resources (the A2A docs cover it).
- IBM's Agent Communication Protocol merging into A2A in August 2025 (AAIF post).

## Five open-source A2A repos (licences checked 2026-12-15 with the GitHub API; none archived; none installed or run)

All five come from the A2A project (github.com/a2aproject), now hosted by the Agentic AI Foundation. Check each before installing: who makes it, its licence, and what its install step runs.

- **A2A** (Apache-2.0): the specification, the protocol definition (`specification/a2a.proto`) and the docs site's source. Nothing to install. https://github.com/a2aproject/A2A
- **a2a-python** (Apache-2.0): the "Official Python SDK for the Agent2Agent (A2A) Protocol". Install: `pip install a2a-sdk` or `uv add a2a-sdk`; extras add servers, gRPC, databases and tracing. Latest release v1.4.1, 8 December 2026. https://github.com/a2aproject/a2a-python
- **a2a-js** (Apache-2.0): the "Official JavaScript SDK for the Agent2Agent (A2A) Protocol". Install: `npm install @a2a-js/sdk`. https://github.com/a2aproject/a2a-js
- **a2a-samples** (Apache-2.0): "Samples using the Agent2Agent (A2A) Protocol", example agents to learn from. Samples run code and may call paid model APIs: read each one first, and run it only in a container with a throwaway key. https://github.com/a2aproject/a2a-samples
- **a2a-inspector** (Apache-2.0): "Validation Tools for A2A Agents": it fetches an agent's card and tests the agent. Install: `go install github.com/a2aproject/a2a-inspector@v1.0.0-alpha.2`, or `docker run --rm -p 127.0.0.1:8080:8080 ghcr.io/a2aproject/a2a-inspector` (bound to your own machine only). https://github.com/a2aproject/a2a-inspector

Not listed: the MCP project's own repos are mid-move from MIT to Apache-2.0 (their LICENSE files say so), so GitHub shows no single licence for them today.

Written from these sources, checked 2026-12-15:
- A2A home page: https://a2a-protocol.org/latest/
- A2A docs, A2A and MCP: https://a2a-protocol.org/latest/topics/a2a-and-mcp/
- A2A specification: https://a2a-protocol.org/latest/specification/
- Google Developers Blog, Announcing the Agent2Agent Protocol (9 April 2025): https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/
- Linux Foundation press release (23 June 2025): https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents
- Agentic AI Foundation, A2A joins AAIF (17 August 2026): https://aaif.io/blog/a2a-joins-aaif
- Anthropic, Introducing the Model Context Protocol (25 November 2024): https://www.anthropic.com/news/model-context-protocol
- MCP docs: https://modelcontextprotocol.io/docs/getting-started/intro

The mug shop, the clay supplier, `clay-supplier.example` and the stock answer are our example, not output from any agent. Nothing here says A2A or MCP was used in production, or that either makes agents reliable. For MCP basics, see our "What Is MCP?" video: https://youtu.be/r4YtyIINoD8 For your first subagent, see our Claude Agents video: https://youtu.be/ftv2jAhIZHs

Nothing here was run for the video. Not affiliated with Anthropic, Google, the Linux Foundation, the Agentic AI Foundation or the A2A project.
