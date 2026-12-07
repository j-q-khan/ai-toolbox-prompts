# Amazon Bedrock AgentCore services, in AWS's words (checked 2026-12-06)
# Source: docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html

## The four a first agent meets
- Runtime: "A secure, serverless runtime environment purpose-built for deploying and scaling dynamic AI agents and tools."
- Memory: "short-term memory for multi-turn conversations and long-term memory that persists across sessions". The quickstart's template adds one.
- Gateway: "A secure way to convert your APIs, Lambda functions, and existing services into Model Context Protocol (MCP)-compatible tools and also connect to pre-existing MCP servers".
- Identity: "A secure, scalable agent identity, access and authentication management service which is compatible with existing identity providers".

## The rest, in the docs' order
- Harness: "A managed agent loop that lets you define and invoke AI agents with a single API call." (What agentcore create makes when you leave out --template.)
- Code Interpreter: "An isolated sandbox environment for agents to execute code".
- Browser: "A fast and secure cloud-based browser runtime environment to enable AI agents to interact with web applications".
- Observability: "A unified view to trace, debug and monitor agent performance in production."
- Payments: "A fully managed service that lets AI agents make and accept payments."
- Evaluations: "A purpose-built evaluation service for automated, consistent, and data-driven agent assessment."
- Optimization: "A continuous improvement service that uses AI-generated recommendations, versioned configuration bundles, and A/B testing".
- Policy: "A capability that provides deterministic control to ensure agents operate within defined boundaries and business rules".
- Registry: "A centralized catalog for discovering and managing agents, MCP servers, tools, skills and custom resources across your organization."

## Prices (AgentCore pricing page, consumption rates, was this when checked on December 6, 2026)
- "consumption-based pricing with no upfront commitments or minimum fees"
- Runtime v2 CPU (arm): $0.1276 per vCPU-hour. x86: $0.1505.
- Runtime v2 Memory (arm): $0.0169 per GB-hour. x86: $0.0199.
- Short-Term Memory ingestion: $1.00 per GB.
- Gateway API invocations: $0.005 per 1,000 invocations.
- Identity: "available at no additional charge to customers when they use it through either AgentCore Runtime or AgentCore Gateway".
- Claude's per-token price: Amazon's Bedrock pricing page, aws.amazon.com/bedrock/pricing
- Free tier: the pricing page says "New AWS customers receive up to $200 in Free Tier credits." The AWS Free Tier page lists AgentCore as "Paid plan exclusive".
