# Agent Orchestration, Part 18: 5 Open-Source Repos for Agent Memory, Routing and Checks

Files for the video "5 Open-Source Repos for Agent Memory, Routing and Checks" (The AI Toolbox), the last part of the Agent Orchestration series.

- `telemetry-off.env`: the settings that turn off the default usage data of Mem0, Harbor and a self-hosted Langfuse. Example, written from each one's own docs and code; not run. Set the Mem0 and Harbor lines in the environment of the shell that runs your app or `harbor run` (neither loads a `.env` file by itself); for a self-hosted Langfuse, put its line in the `.env` file beside its `docker-compose.yml`.
- `BUILD-PROMPT.md`: paste it into Claude Code (the coding agent from Anthropic, maker of Claude) or another AI assistant. It asks what your agent team is missing, suggests one of the five repos, and checks it from the repo's own pages. It installs nothing and runs no code.

Everything below was read as text on 2026-12-15 (commit feeds, repo pages, README, LICENSE and docs files). Nothing was installed or run. The mug shop in the starter ideas is invented. No repo here is claimed to make agents reliable.

## The five repos (checked 2026-12-15)

| Repo | Maker | What it's for | Licence (LICENSE file) | Archived | Last commit |
|---|---|---|---|---|---|
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | Mem0, the company of the same name | a memory layer: agents save facts about each user and search them later | Apache-2.0 | no | 2026-12-08 |
| [langchain-ai/langmem](https://github.com/langchain-ai/langmem) | LangChain, an AI developer-tools company | helps agents "learn and adapt from their interactions over time", including rewriting an agent's own prompt from feedback | MIT | no | 2026-12-14 |
| [aurelio-labs/semantic-router](https://github.com/aurelio-labs/semantic-router) | Aurelio AI, an AI consultancy ("Consultancy and Development") | picks a route for each message by comparing its meaning with example sentences for each route | MIT | no | 2026-12-08 |
| [langfuse/langfuse](https://github.com/langfuse/langfuse) | ClickHouse, a database company (Langfuse has been "part of ClickHouse" since January 2026) | traces every step of a run with its tokens and cost, and runs evaluations (model as judge, code checks, human labels) | MIT, except the `ee` folders (Langfuse Enterprise licence) | no | 2026-12-15 |
| [harbor-framework/harbor](https://github.com/harbor-framework/harbor) | the Harbor Framework Team, "the creators of Terminal-Bench" (a public test for coding agents, hosted by Stanford, Harbor and the Laude Institute) | runs an agent such as Claude Code on many tasks, each in its own container, and scores each one | Apache-2.0 | no | 2026-12-15 |

MIT and Apache-2.0 both let you use, change and share the code, including at work, as long as you keep the licence notice (Apache-2.0 also has a patent clause and asks you to mark files you changed). Langfuse's `ee` folders are under a separate commercial licence. Read each LICENSE file yourself.

`aurelio-labs/semantic-router` and `vllm-project/semantic-router` are two different projects with the same name. This video means Aurelio's.

## Install lines, and what each install runs (read, not run)

Install any of them in a new, empty folder outside your projects, inside a virtual environment, with a throwaway API key that has a low spending limit and no real data, and with its usage data turned off first (`telemetry-off.env`). Mem0, LangMem and Harbor call a paid model API once you use them; Langfuse does only for model-as-judge evaluations; Semantic Router's local quick start needs no key.

| Repo | Install line (from its README) | What that install runs |
|---|---|---|
| Mem0 | `pip install mem0ai` | Downloads the `mem0ai` package and its dependencies from PyPI. No script of its own runs at install. The README also offers `mem0ai[nlp]`, which needs a second step that downloads a spaCy language model; a self-hosted server (`cd server && make bootstrap`, or `docker compose up -d`), which starts several containers; a CLI whose `mem0 init --agent` creates a hosted Mem0 account and key; and `npx skills add …`, which installs skills into your coding agent. None of those is needed for the library. |
| LangMem | `pip install -U langmem` | The `langmem` package from PyPI. Then it needs a model provider's API key in your environment (the README's example uses Anthropic's). |
| Semantic Router | `pip install -qU "semantic-router[fastembed]"` | The `semantic-router` package from PyPI with FastEmbed, so the quick start's small embedding model runs on your own machine with no API key; that model is downloaded the first time you use it. For the 1.x line only, the README pins the version range `"semantic-router>=1,<2"`. |
| Langfuse (self-hosted) | `git clone --depth=1 https://github.com/langfuse/langfuse.git`, then `cd langfuse` and `docker compose up` | Copies the repo, then pulls and starts seven containers from `docker-compose.yml`: the Langfuse web app, its worker and its AI gateway, ClickHouse and Postgres (databases), Redis (a cache) and MinIO (file storage). Change every default password in that file before you start it. To send traces from your code you also install its SDK (`pip install langfuse`), a PyPI package. |
| Harbor | `uv tool install harbor` (or `pip install harbor`) | The `harbor` command-line tool from PyPI. `uv` is a separate tool; its quick installer downloads a script and runs it in your shell straight away, so it isn't copied here: install uv from a package manager instead, as listed on uv's own installation page (https://docs.astral.sh/uv/getting-started/installation/), or use the `pip` line. Running a benchmark then starts Docker containers on your machine ("This will launch the benchmark locally using Docker"). |

## The catch for each (from its own pages)

- **Mem0:** "Mem0 requires an LLM to function, with `gpt-5-mini` from OpenAI as the default", and OpenAI's `text-embedding-3-small` for embeddings, so saving a memory is a model call you pay for. Telemetry is on by default (`MEM0_TELEMETRY`, default "True" in its code, sent to PostHog); set `MEM0_TELEMETRY=false` to turn it off. The README's benchmark numbers "reflect Mem0's managed platform", not the open-source library.
- **LangMem:** the quick start's `InMemoryStore` "keeps memories in process memory—they'll be lost on restart"; for memories that last you need a database-backed store (the README names `AsyncPostgresStore`). It fits best inside LangGraph, LangChain's agent-graph library.
- **Semantic Router:** "By default the best route always wins", so a message that fits no route still gets one. Its fix: calibrate on a few labelled example messages (including some that should match nothing, labelled `None`) and set a confidence threshold, so it can say "none of these".
- **Langfuse:** hosting it yourself means running seven services, databases included. "By default, Langfuse automatically reports basic usage statistics of self-hosted instances", not "raw traces, prompts, observations, scores, or dataset contents"; set `TELEMETRY_ENABLED=false` to turn it off. Features in the `ee` folders need a commercial licence.
- **Harbor:** each task runs in its own container (Docker locally, or a paid cloud sandbox), and each run spends model tokens, many at once if you raise `--n-concurrent`. Usage telemetry "is enabled by default"; set `HARBOR_TELEMETRY=off`. It doesn't collect "Task instructions, prompts, or local task names".

## A mug-shop starter for each (ideas, not run)

The invented shop sells handmade mugs. Its agents research a new mug, write its page, check it and publish it, and a help desk answers customers.

- **Mem0:** the help desk calls `memory.add(...)` after each chat with the customer's `user_id`, and `memory.search(...)` before answering, so a regular who always asks for gift wrap gets it offered without asking. Keep order numbers and addresses out of memory.
- **LangMem:** collect the checker's notes on the last twenty pages (for example "added the size in millilitres", "removed 'dishwasher safe', not confirmed") as feedback, and feed them to LangMem's prompt optimizer so it suggests a better writer prompt. Read the suggestion and approve it yourself before the writer uses it.
- **Semantic Router:** three routes with five example messages each: `returns` ("my mug arrived chipped"), `sales` ("twelve mugs for a coffee shop?") and `shipping` ("where's my order?"). Calibrate with a few messages that fit none (labelled `None`), set a threshold, and send anything with no route to a person.
- **Langfuse:** send a trace for every page the four agents make, tagged with the mug's name, so you can see which agent's step costs the most tokens, then score each finished page with a small model-as-judge check ("does the price match the price list?").
- **Harbor:** twenty tasks named like `write-page-speckled-mug`, each with an `instruction.md` ("write the product page for this mug from `facts.json`"), and a `tests/test.sh` that writes a reward of 1 only if the page's price and size match `facts.json`. Run them with the writer's old prompt and the new one, and compare the rewards.

## Where these appeared earlier in the series

- Mem0 was in the memory video (Part 9).
- Harbor was in the evaluation video (Part 11), with Inspect, promptfoo and DeepEval in its repo list.
- Langfuse was in the observability video (Part 12).
- Semantic Router (Aurelio's) was in the routing video's repo list (Part 6), and LangMem in the self-improving agents video's (Part 16).

## Left out of the video (for room)

- **RouteLLM** ([lm-sys/RouteLLM](https://github.com/lm-sys/RouteLLM), Apache-2.0, from LMSYS): routes each query between a strong and a cheaper model. Its last commit was 2024-08-10, so it isn't listed as an active pick; the routing video (Part 6) covers its paper.
- **Letta** ([letta-ai/letta](https://github.com/letta-ai/letta), Apache-2.0): "Platform for stateful agents"; last commit 2026-10-18.
- **Inspect** ([UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai), MIT, from the UK AI Security Institute), **promptfoo** ([promptfoo/promptfoo](https://github.com/promptfoo/promptfoo), MIT, now part of OpenAI) and **DeepEval** ([confident-ai/deepeval](https://github.com/confident-ai/deepeval), Apache-2.0): other ways to test agents and prompts (Part 11's list).
- Arize Phoenix is left out on purpose: it is under the Elastic License 2.0, which is source-available, not open source.
- Semantic Router's decision models and chained routers; Mem0's self-hosted server and hosted platform; LangMem's background memory manager; Langfuse's datasets and prompt management; Harbor's cloud sandboxes and RL rollouts.
