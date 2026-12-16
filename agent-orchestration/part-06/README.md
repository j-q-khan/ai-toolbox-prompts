# Agent Orchestration, Part 6: Agent Routing

Files for the video "Agent Routing: Send Each Job to the Right Model" (The AI Toolbox).

- `checker.md`: an example Claude Code subagent for an invented small shop that sells handmade mugs. Its description routes page checks to it (Claude "uses each subagent's description to decide when to delegate tasks"), and its `model: opus` line routes it to Opus. It goes in your project's `.claude/agents/` folder.
- The routing table and the other two workers are below.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It lists your subagents, drafts a routing table, sharpens overlapping descriptions and adds model lines, and changes a file only after you say yes. It starts no agent.

## The mug shop's routing table (example, not run)

| Job | Subagent | Model line | Why |
|---|---|---|---|
| Pull the mug's facts from `mug.txt` | researcher | `model: haiku` | A simple task; the docs suggest Haiku "for simple tasks" |
| Write the page from the facts | writer | none | Follows your session's model, the one `/model` sets |
| Check the page against the facts | checker | `model: opus` | A wrong price is the shop's costliest mistake |
| Publish | a person | none | No agent publishes |

`.claude/agents/researcher.md`
```markdown
---
name: researcher
description: Pulls a mug's facts from a file into a short list. Use only for research.
tools: Read
model: haiku
---

Load the file you're given. Return only its facts, as a short list.
Invent nothing. Change no files.
```

`.claude/agents/writer.md`
```markdown
---
name: writer
description: Writes a mug page from a list of facts. Use only for writing pages.
tools: Read
---

Write the page from the facts you're given, and only those.
Return the page text. Don't save or publish anything.
```

## What routes where (Claude Code docs, checked 2026-12-15)

- **By job:** "Claude uses each subagent's description to decide when to delegate tasks." The docs ask for descriptions "specific enough to route to the right subagent". Our own example, not from the docs: two vague, overlapping ones could send a job to the wrong worker.
- **By model, per subagent:** the `model` line takes `sonnet`, `opus`, `haiku`, `fable`, a full model ID, or `inherit`. With no line, "a subagent you define runs on the same model as the conversation that starts it."
- **Your session:** `/model <alias|name>` switches "immediately", and `/model` "saves your choice as the default for new sessions". To switch for this session only, open the picker with `/model` and press `s` on the model's row.
- **A `/model` switch reaches subagents with no model line:** "To keep a custom subagent on a smaller model, set `model` in its definition."
- **`opusplan`:** "uses `opus` during plan mode, then switches to `sonnet` for execution". Plan mode is where Claude "explores the codebase and proposes an approach for your approval" (Shift+Tab cycles to it).
- **All subagents at once:** the `CLAUDE_CODE_SUBAGENT_MODEL` environment variable sets "The default model for subagents ... that aren't assigned a model another way"; a definition's `model` field still wins.
- **Cost:** "The subagent's own requests still draw on your usage. To spend less on them, choose a smaller model for a subagent." The costs page also says Sonnet "costs less than Opus". No prices are given here.

## A trained router: RouteLLM

RouteLLM (LMSYS, "a 501(c)(3) non-profit focused on incubating open-source projects and research") routes each request to "a stronger, more expensive model and a cheaper but weaker model". Its paper (26 June 2024) reports that it "significantly reduces costs-by over 2 times in certain cases-without compromising the quality of responses"; its README reports routers that "reduce costs by up to 85%" while keeping "95% GPT-4 performance" on MT Bench. Both are the authors' claims, on their own benchmarks. It routes by a "cost threshold", and the README recommends "calibrating thresholds using a sample of your incoming queries". Its examples use OpenAI's GPT-4 as the strong model, so they need provider API keys.

## Five open-source routing repos (licences checked 2026-12-15 from each repo's LICENSE file; none installed or run)

Check each before installing: who makes it, its licence, and what its install step runs.

- RouteLLM (LMSYS, Apache-2.0): "a framework for serving and evaluating LLM routers", with trained routers that pick a strong or weak model per request. Install: `pip install "routellm[serve,eval]"`. https://github.com/lm-sys/RouteLLM
- LiteLLM (BerriAI, MIT outside the `litellm/enterprise/` folder, which has its own licence): "an open source AI Gateway" to many model providers, with load balancing and an auto router. Our LiteLLM video covers it: https://youtu.be/UHReA1P0zLE . https://github.com/BerriAI/litellm
- vLLM Semantic Router (the vLLM project, Apache-2.0): "selects or combines models for each call, guided by your policy". Its README's install pipes a remote script into bash (`curl -fsSL https://vllm-sr.ai/install.sh | bash ...`): read that script first. https://github.com/vllm-project/semantic-router
- Semantic Router (Aurelio AI, MIT): "a superfast decision-making layer for your LLMs and agents" that compares a request's meaning with your routes. Install: `pip install -qU "semantic-router>=1,<2"`. https://github.com/aurelio-labs/semantic-router
- Claude Cookbooks, agent patterns (Anthropic, MIT): the "Reference implementation for Building Effective Agents", whose Basic Workflows notebook has a small `route()` function. Notebooks only; they call the Claude API with your key. https://github.com/anthropics/claude-cookbooks/tree/main/patterns/agents

Written from these sources, checked 2026-12-15:
- Claude Code docs, Model configuration: https://code.claude.com/docs/en/model-config
- Claude Code docs, Create custom subagents: https://code.claude.com/docs/en/sub-agents
- Claude Code docs, Manage costs: https://code.claude.com/docs/en/costs
- Anthropic, Building effective agents (19 December 2024): https://www.anthropic.com/engineering/building-effective-agents
- RouteLLM paper (26 June 2024): https://arxiv.org/abs/2406.18665

The mug shop, its workers, their wording and the model picks are our example, not defaults from any tool. Making your first subagent is covered in our Claude Agents series, Part 2.

Nothing here was run for the video. Not affiliated with Anthropic, LMSYS, BerriAI (LiteLLM), the vLLM project, Aurelio AI or OpenAI.
