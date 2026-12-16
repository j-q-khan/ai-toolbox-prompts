# Full code: A2A vs MCP: The A2A Protocol Explained

This video's file, our own, written from the A2A specification (latest released version 1.0.0, `specification/a2a.proto`, checked 2026-12-15). It's an Agent Card for the invented clay supplier, shaped after the spec's sample card with only the fields v1.0 requires plus `provider` and one skill's `examples`; JSON has no comments, so the "example" note sits in its `description`. Example from "A2A vs MCP"; the supplier and `clay-supplier.example` are invented; not run.

### agent-card.json
```
{
  "name": "Clay Supplier Stock Agent",
  "description": "Example from 'A2A vs MCP' (invented clay supplier, not a real agent, not run). Answers stock and shipping questions about mug blanks.",
  "supportedInterfaces": [
    {
      "url": "https://stock.clay-supplier.example/a2a/v1",
      "protocolBinding": "JSONRPC",
      "protocolVersion": "1.0"
    }
  ],
  "provider": {
    "organization": "Invented Clay Supplier",
    "url": "https://clay-supplier.example"
  },
  "version": "1.0.0",
  "capabilities": {
    "streaming": false,
    "pushNotifications": false
  },
  "defaultInputModes": ["text/plain"],
  "defaultOutputModes": ["text/plain"],
  "skills": [
    {
      "id": "check-stock",
      "name": "Check stock",
      "description": "Says how many of an item are in stock and when they can ship.",
      "tags": ["stock", "shipping", "mugs"],
      "examples": ["Do you have 50 blue mugs, and when can they ship?"]
    }
  ]
}
```
