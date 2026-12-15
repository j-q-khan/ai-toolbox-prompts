# Agent Orchestration, Part 2: Graph Engineering Explained

Files for the video "Graph Engineering Explained: What Comes After Loop Engineering" (The AI Toolbox).

- `shop-graph.md`: an example graph sheet for an invented small shop adding a new handmade mug. Four boxes (nodes: research, write, check, publish, each marked agent or plain code), the arrows between them (edges), one way back from check to write with a limit of two tries, what happens when the limit is reached, and a cost note. Copy it and fill it in for your own task. It's a planning sheet, not a program: there's nothing to run.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It asks about your task, helps you mark each step as code or agent, makes you set a limit on every way back, tells you honestly when a plain numbered list would do, and writes one `my-graph.md` in a folder you name, only after you say yes. It builds nothing, starts no agents and installs nothing.

Written from these sources, checked 2026-12-15:
- LangChain, "3 Years of Graph Engineering with LangGraph" (22 July 2026): https://www.langchain.com/blog/3-years-of-graph-engineering-with-langgraph
- Google Cloud, "Graph Workflows in ADK: Everything You Need to Know" (30 September 2026): https://cloud.google.com/blog/topics/developers-practitioners/graph-workflows-in-adk-everything-you-need-to-know

The two-tries limit is our example, not a default from any tool.

More on graph engineering (facts checked 2026-12-15):
- Google Cloud's blog (30 September 2026): "Graph engineering is the design work: breaking a task into nodes, connecting them with edges, and deciding where code, models, or people control the next step."
- The five names, in the order LangChain lists them (22 July 2026): prompt engineering, context engineering, harness engineering, loop engineering, graph engineering. LangChain calls loop engineering "a simple version" of graphs.
- Who named it: nobody agrees. The earliest close match we found is the AlphaCodium paper (16 January 2024), "From Prompt Engineering to Flow Engineering", in its title. LangChain says the term "surfaced this weekend" in July 2026, after a post on X. Google's cloud blog used it on 30 September 2026.
- The critics: LangChain, which sells LangGraph, says "Graph engineering isn't a new idea" and "You can think of this as a state machine". It also says it moved early deep research from predefined graphs to "a more agentic core loop", so a graph isn't always the answer.
- The other names, at their sources: Anthropic, "Effective context engineering for AI agents" (29 September 2025), https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents ; Birgitta Böckeler, "Harness engineering for coding agent users" (2 April 2026), https://martinfowler.com/articles/harness-engineering.html ; Addy Osmani, "Loop Engineering" (7 June 2026), https://addyosmani.com/blog/loop-engineering/

Five open-source graph toolkits (licences checked 15 December 2026 on GitHub; we ran none of them):
- LangGraph, by LangChain, MIT: agent steps as a graph of nodes and edges, in Python. https://github.com/langchain-ai/langgraph
- Agent Development Kit for Python, by Google, Apache-2.0: its README lists a graph-based workflow runtime with routing and human-in-the-loop steps. https://github.com/google/adk-python
- Microsoft Agent Framework, by Microsoft, MIT: graph-based workflows in Python and .NET. https://github.com/microsoft/agent-framework
- CrewAI, by CrewAI Inc., MIT: Flows, for step-by-step control around teams of agents. https://github.com/crewAIInc/crewAI
- AlphaCodium, by CodiumAI (now Qodo), AGPL-3.0: the code for the flow-engineering paper, a research project. https://github.com/Codium-ai/AlphaCodium

Nothing here was run for the video. Not affiliated with Anthropic, LangChain, Google, Microsoft, CrewAI, Qodo (CodiumAI), Thoughtworks or X.
