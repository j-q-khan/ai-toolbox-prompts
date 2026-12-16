# Agent Orchestration, Part 11: Agent Evaluation

Files for the video "Agent Evaluation: How to Tell If an AI Agent Did the Job" (The AI Toolbox).

- `score-sheet.yaml`: an example score sheet for an invented small shop that sells handmade mugs, whose agents research a mug, then write and check its product page. It's shaped after the illustrative YAML in Anthropic's post "Demystifying evals for AI agents" (January 9, 2026). **No tool loads this file as is**: it's a plan for the scripts and checks you write next. Not run.
- `BUILD-PROMPT.md`: paste it into Claude Code or another AI assistant. It helps you write a score sheet for one job your agents do, and changes a file only after you say yes. It starts no agent and runs nothing.

## The idea, from Anthropic's post (checked 2026-12-15)

Anthropic (maker of Claude) splits a run into two parts:
- The **transcript** "(also called a trace or trajectory)": everything the agent said and did on the way, "including outputs, tool calls, reasoning, intermediate results".
- The **outcome**: "the final state in the environment at the end of the trial". The post's example: a flight-booking agent may say "Your flight has been booked", but "the outcome is whether a reservation exists in the environment's SQL database". In the mug shop, the outcome is the page file.

Grade the outcome: "it's often better to grade what the agent produced, not the path it took", because "agents regularly find valid approaches that eval designers didn't anticipate". Keep the transcript: "When a task fails, the transcript tells you whether the agent made a genuine mistake or whether your graders rejected a valid solution."

## Three kinds of grader

"Agent evaluations typically combine three types of graders: code-based, model-based, and human."
- **Code-based** (a script: string matches, tests, checking the end state): "Fast", "Cheap", "Objective", "Reproducible"; but "Brittle to valid variations".
- **Model-based** (a second model with a rubric): "Flexible", "Captures nuance"; but "Non-deterministic", "More expensive than code", and it "Requires calibration with human graders for accuracy".
- **Human** (you, or experts): "Gold standard quality"; but "Expensive" and "Slow". The post suggests you "sample transcripts to read weekly".

## Run it more than once: pass@k and pass^k

"Because model outputs vary between runs, we run multiple trials." The post uses two counts:
- **pass@k**: "the likelihood that an agent gets at least one correct solution in k attempts". Use it "for tools where one success matters".
- **pass^k**: "the probability that all k trials succeed". Use it "for agents where consistency is essential". The post's sum: "If your agent has a 75% per-trial success rate and you run 3 trials, the probability of passing all three is (0.75)³ ≈ 42%."

Every trial is a full run, so it costs a full run's tokens. Start small: "20-50 simple tasks drawn from real failures is a great start."

## Left out of the video (in the post)

- Grading the transcript itself (turns taken, tool calls, token use) as tracked numbers next to the grade.
- Scoring a task: "weighted (combined grader scores must hit a threshold), binary (all graders must pass), or a hybrid".
- A reference solution per task, "a known working output that passes all graders".
- Isolated trials: each "starting from a clean environment", because leftover files can skew results.
- Graders that can be cheated: "The agent shouldn't be able to easily 'cheat' the eval."
- For model graders: give the judge a way out ("return 'Unknown'"), and grade each part of the rubric with its own judge.
- Evals are one layer: production monitoring, A/B tests, user feedback and human studies fill the gaps (the post's "Swiss Cheese Model").

## Five open-source tools for testing agents (licences checked 2026-12-15 with the GitHub API; none archived; none installed or run)

Check each before installing: who makes it, its licence, and what its install step runs. Each is a normal package install from its maker; none pipes a remote script into a shell. None of them is made by Anthropic. Most call a model provider's API, so they need a key, and every run costs tokens.

- **Harbor** (the Harbor project, from the creators of the Terminal-Bench test; Apache-2.0): "a framework ... for evaluating and optimizing agents and language models". It runs agents such as Claude Code, OpenHands and Codex CLI on many tasks, each in a container (a sealed-off copy of a system). Anthropic's post names it. Install: `uv tool install harbor` or `pip install harbor`. Latest release v0.28.0, 4 December 2026. https://github.com/harbor-framework/harbor
- **Inspect** (UK AI Security Institute, a UK government body; MIT): "a framework for large language model evaluations", with "tool usage, multi-turn dialog, and model graded evaluations". Install: `pip install inspect-ai` (its docs), plus a model provider's package and key. https://github.com/UKGovernmentBEIS/inspect_ai
- **promptfoo** (now part of OpenAI, maker of ChatGPT; MIT): "a CLI and library for evaluating and red-teaming LLM-based apps", set up with config files. Install: `npm install -g promptfoo` (also `brew` or `pip`). Its quick start sets `OPENAI_API_KEY`. https://github.com/promptfoo/promptfoo
- **DeepEval** (Confident AI; Apache-2.0): a Python test kit with agent scores such as "Task Completion — evaluate whether an AI agent accomplished its goal". Install: `pip install -U deepeval`. Its README also promotes Confident AI's paid platform; the kit works without it. https://github.com/confident-ai/deepeval
- **autoevals** (Braintrust; MIT): ready-made scorers, "LLM-as-a-judge", heuristic and statistical. Install: `pip install autoevals` or `npm install autoevals`. By default it uses your `OPENAI_API_KEY`, and without `OPENAI_BASE_URL` set it can send requests through the Braintrust gateway: check where your data goes. https://github.com/braintrustdata/autoevals

Written from these sources, checked 2026-12-15:
- Anthropic, Demystifying evals for AI agents: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- The five repos' READMEs, above.

The mug shop, its agents, `pages/blue-mug.html`, `prices.csv` and the prices are our example, not defaults from any tool. Nothing here says any tool was used in production, or that evaluation makes agents reliable. For your first subagent, see our Claude Agents video: https://youtu.be/ftv2jAhIZHs

Nothing here was run for the video. Not affiliated with Anthropic, the Harbor project, the UK AI Security Institute, OpenAI, Confident AI or Braintrust.
