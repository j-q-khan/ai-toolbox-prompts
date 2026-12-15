# Agent Orchestration, Part 9: Agent Memory Explained

Files for the video "Agent Memory Explained: What AI Agents Remember, and Where" (The AI Toolbox).

- `checker.md`: an example Claude Code subagent for an invented small shop that sells handmade mugs. It goes in `.claude/agents/checker.md` in your repo. `memory: project` gives it its own notes folder, `.claude/agent-memory/checker/`, inside the repo; its two prompt lines tell it to check those notes before each check and save any new mistake after.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It helps you sort what your agents should remember into the right place, and drafts a subagent with its own memory, changing a file only after you say yes. It starts no agent.

Our example, written from Claude Code's docs (2026-12-15); the shop is invented. Not run.

## The three places an agent remembers (checked 2026-12-15)

**Short-term: the context window.** Claude Code: "Each Claude Code session begins with a fresh context window." LangGraph (LangChain's library for agent graphs) calls this a thread: "Short-term memory lets your application remember previous interactions within a single thread or conversation", and a checkpointer saves it so the thread "can be resumed at any time".

**Long-term: files or a store that last.**
- **CLAUDE.md**: you write it ("Instructions and rules"); it loads every session. Keep it short: "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence."
- **Auto memory**: Claude writes it ("Learnings and patterns"), from your corrections and preferences. It lives in `~/.claude/projects/<project>/memory/`, with `MEMORY.md` as the index; "the first 200 lines or 25KB of MEMORY.md, whichever comes first, load at session start". Type `/memory` in a session to see your memory files and turn auto memory on or off. To turn it off for a project, set `"autoMemoryEnabled": false` in the project settings, or set `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`.
- Both are context, not rules Claude must obey: "They aren't enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook instead."
- **A subagent's own memory**: the `memory` field in its file. Scopes: `user` (`~/.claude/agent-memory/<name>/`, across all your projects), `project` (`.claude/agent-memory/<name>/`, "project-specific and shareable via version control") and `local` (`.claude/agent-memory-local/<name>/`, not checked in). With memory on, the first 200 lines or 25KB of its `MEMORY.md` go into its system prompt, and "Claude Code adds Read, Write, and Edit to the subagent's tools, and they work outside the memory directory too", so a checker with memory can change any file it can reach; to remove one of those tools, list it in `disallowedTools`. It's part of auto memory: if auto memory is off, the field does nothing.
- **LangGraph's store**: long-term memory "is shared across conversational threads", saved as JSON documents under a namespace and key.

**Shared: what several agents see.**
- Subagents you define load "every level of the CLAUDE.md hierarchy the main conversation loads". The built-in Explore and Plan subagents skip it, and `omitClaudeMd: true` turns it off for one of yours.
- Auto memory is "Per repository, shared across worktrees": every worktree and subfolder of one git repo shares one memory folder. "Auto memory is machine-local", so a teammate's computer doesn't see it.
- A subagent's `project` memory sits in the repo, so it can be committed and shared with your team; other agents don't load it.

LangGraph's docs also split long-term memory into semantic ("retention of specific facts and concepts"), episodic ("recalling past events or actions") and procedural ("remembering the rules used to perform tasks"). The video leaves that out to keep to one idea.

## Building memory yourself: Anthropic's memory tool (Claude API)

"The memory tool lets Claude store and retrieve information across conversations in a directory of memory files." You add `{"type": "memory_20250818", "name": "memory"}` to the request's tools. "The memory tool operates client-side: Claude requests file operations, and your application runs them." The commands are view, create, str_replace, insert, delete and rename, under `/memories`. Validate every path: "A malicious path such as /memories/../../secrets.env can reach files outside the /memories directory." https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool

## Five open-source memory tools (licences checked 2026-12-15 with the GitHub API and LICENSE files; none archived; none installed or run)

Check each before installing: who makes it, its licence, and what its install step runs. None of them is made by Anthropic.

- Mem0 (Mem0, Apache-2.0): "The Memory Layer for AI Agents". Install: `pip install mem0ai` or `npm install mem0ai`, normal package installs. Its README's benchmark scores "reflect Mem0's managed platform"; open-source users "should expect directionally similar gains but not identical numbers". https://github.com/mem0ai/mem0
- LangGraph (LangChain, MIT): threads with checkpointers for short-term memory, stores for long-term memory. Install: `pip install -U langgraph`. https://github.com/langchain-ai/langgraph
- Graphiti (Zep, Apache-2.0): "a framework for building and querying temporal context graphs for AI agents". Install: `pip install graphiti-core`; it needs a graph database, which its README starts with a Docker command. https://github.com/getzep/graphiti
- Cognee (topoteretes, Apache-2.0): "a free open-source AI memory platform that gives AI agents persistent long-term memory across sessions". Install: `uv pip install cognee`. https://github.com/topoteretes/cognee
- The official MCP memory server, "Knowledge Graph Memory Server" (the Model Context Protocol project; its LICENSE says it is moving from MIT to Apache-2.0): covered in our Claude Memory video. https://github.com/modelcontextprotocol/servers/tree/main/src/memory

Written from these sources, checked 2026-12-15:
- Claude Code docs, How Claude remembers your project: https://code.claude.com/docs/en/memory
- Claude Code docs, Create custom subagents: https://code.claude.com/docs/en/sub-agents
- Claude API docs, Memory tool: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- LangGraph docs, Memory overview: https://docs.langchain.com/oss/python/langgraph/memory

The mug shop, its agents, the file name and the prompt lines are our example, not defaults from any tool. Making your first subagent is covered in our Claude Agents series, Part 2.

Nothing here was run for the video. Not affiliated with Anthropic, LangChain, Mem0, Zep or Cognee.
