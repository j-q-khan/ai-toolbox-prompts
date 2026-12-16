Paste this into Claude Code or another AI assistant. It helps you choose one of five open-source repos for what goes around an agent team (memory, routing, tracing, testing) and checks it from its own pages. It installs nothing and runs no code. Written from each repo's README, docs and licence (checked 2026-12-15) for the video "5 Open-Source Repos for Agent Memory, Routing and Checks". Nothing here was installed or run for the video.

Goal: help me choose one repo to add to my agent team, from Mem0 (mem0ai/mem0), LangMem (langchain-ai/langmem), Semantic Router (aurelio-labs/semantic-router), Langfuse (langfuse/langfuse) and Harbor (harbor-framework/harbor), and check it before I install it.

Steps, in order. Ask me before changing any file:
1. Ask me what my agents do, in one or two sentences, which language I use, which model provider I use, and what goes wrong today: they forget users, they repeat the same mistake, messages reach the wrong agent, I can't see what a run did or cost, or I can't tell whether a change made things better.
2. Suggest one repo and say why in two sentences: forgetting users is Mem0, repeating mistakes is LangMem, wrong agent is Semantic Router, can't see the run is Langfuse, can't tell if a change helped is Harbor. If one agent and a plain prompt would do, say so.
3. Check that repo as text only, from its GitHub page, README, LICENSE file and docs: who makes it, the licence, whether it's archived, the date of the last commit, the install line and what that install runs, which model or API key it needs by default, any usage data it sends by default and the setting that turns it off, and what it needs to run (for example Docker). Mark anything you couldn't confirm as "not confirmed".
4. Show me the check and a starter plan for my team in five lines or fewer, and save them to a file only after I say yes.
5. Tell me, as text only, how to try the repo safely: in a new, empty folder outside my projects, in a virtual environment, with a throwaway API key that has a low spending limit and no real data, and with its usage data turned off.

Safety: install nothing, run no command or code from the repo, create no account, add no skills or plugins, download no models, and print no secret values; send nothing anywhere. If a step fails, stop and tell me.

Output: the repo you suggest, its check, and the starter plan.
