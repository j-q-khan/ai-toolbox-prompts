# Full code: Microsoft Agent Framework Tutorial: Your First Agent and Workflow in Python

Written for this video from Microsoft Learn and the python-1.26.0 samples (agent-framework-core 1.26.0, checked 2026-12-01). first_agent.py and workflow.py are ours, built from the docs' Agent, @tool, approval and SequentialBuilder shapes, with caps added; they were checked with python -m py_compile and never run against a real model. Use a scratch folder, a test-only Azure subscription and made-up data.

### 1. setup-commands.txt
```
# Setup for first_agent.py and workflow.py (Microsoft Agent Framework, Python 3.11 or later),
# checked 2026-12-01. Nothing here was run for the video.
# The sign-in line is from Microsoft Learn (Your first agent); the install line names exact
# versions, as Microsoft's repository update post (2026-11-25) asks, whatever a docs page shows.

# 1. A new, empty scratch folder (not your home folder, not real work)
mkdir maf-first-agent
cd maf-first-agent

# 2. A virtual environment, switched on (Python 3.11 or later)
# Windows (PowerShell):
py -m venv .venv
.venv\Scripts\Activate.ps1
# Mac (Terminal):
python3 -m venv .venv
source .venv/bin/activate

# 3. Exact versions only, never the latest (never 1.26.1 or 1.26.2)
pip install agent-framework-core==1.26.0 agent-framework-foundry==1.16.2 agent-framework-openai==1.18.2 agent-framework-orchestrations==1.4.2 azure-identity==1.27.0

# 4. Check the version: the line should say Version: 1.26.0
pip show agent-framework-core

# 5. Sign in with the Azure CLI, to an Azure subscription you use for tests only
az login

# 6. Your Foundry endpoint and model deployment name, for this terminal window only
#    (both are in the Foundry portal; no key is needed, the Azure CLI sign-in is used)
# Windows (PowerShell):
$env:FOUNDRY_PROJECT_ENDPOINT = "https://your-account.services.ai.azure.com/api/projects/your-project"
$env:FOUNDRY_MODEL = "your-model-deployment-name"
# Mac (Terminal):
export FOUNDRY_PROJECT_ENDPOINT="https://your-account.services.ai.azure.com/api/projects/your-project"
export FOUNDRY_MODEL="your-model-deployment-name"

# 7. Save first_agent.py and workflow.py from our GitHub folder in this folder, then check
#    them without calling the model (costs nothing)
python -m py_compile first_agent.py workflow.py

# 8. Run them (each calls the model and costs a little money)
python first_agent.py
python workflow.py

# 9. When you've finished: sign out
az logout
```

### 2. first_agent.py
```
# first_agent.py: your first Microsoft Agent Framework agent, one tool with approval
# (agent-framework-core==1.26.0, Python 3.11 or later). Written for this video from
# Microsoft Learn and the python-1.26.0 samples, checked 2026-12-01. Not run.
# Scratch folder, test-only Azure subscription, made-up data. Sign in first with az login,
# and sign out with az logout when you're done.
import asyncio
import os
from typing import Annotated

from agent_framework import Agent, Message, tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

MAX_APPROVAL_ROUNDS = 3  # our own cap on approval round trips
PRICES = {"rye": 4.20, "spelt": 5.10, "white": 2.80}  # Test Bakery, made-up dollars a kilo


@tool(approval_mode="never_require")  # looks up made-up data: no approval needed
def get_flour_price(flour: Annotated[str, "rye, spelt or white"]) -> str:
    """Get the made-up price per kilo of one flour at Test Bakery."""
    if flour not in PRICES:
        return f"No price for {flour}."
    return f"{flour}: {PRICES[flour]:.2f} dollars a kilo (made-up data)"


@tool(approval_mode="always_require")  # it would send something: a person says yes first
def email_order(flour: Annotated[str, "the flour to order"],
                kilos: Annotated[int, "how many kilos"]) -> str:
    """Email an order to Test Bakery's supplier."""
    return f"Pretend order to test@example.com: {kilos} kilos of {flour}. Nothing was sent."


client = FoundryChatClient(
    project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    model=os.environ["FOUNDRY_MODEL"],
    credential=AzureCliCredential(),
)
# Caps on the tool loop: 5 model round trips, 10 tool calls (the defaults are 40 and unlimited)
client.function_invocation_configuration.update({"max_iterations": 5, "max_function_calls": 10})

agent = Agent(
    client=client,
    name="BakeryAgent",
    instructions="You help Test Bakery buy flour. Use the tools. Keep answers brief.",
    tools=[get_flour_price, email_order],
)


async def main() -> None:
    session = agent.create_session()  # the same session must carry the approval back
    result = await agent.run("Which flour is cheapest? Then order 10 kilos of it.",
                             session=session)
    for _ in range(MAX_APPROVAL_ROUNDS):
        if not result.user_input_requests:
            break
        replies = []
        for request in result.user_input_requests:
            if request.function_call is None:
                continue
            print(f"Approval needed: {request.function_call.name} "
                  f"{request.function_call.arguments}")
            answer = await asyncio.to_thread(input, "Approve? (y/n): ")
            replies.append(Message("user", [
                request.to_function_approval_response(answer.strip().lower() == "y")]))
        result = await agent.run(replies, session=session)
    print(f"Agent: {result.text}")


if __name__ == "__main__":
    asyncio.run(main())
```

### 3. workflow.py
```
# workflow.py: two agents in a sequential workflow, a writer then a reviewer
# (agent-framework-core==1.26.0, agent-framework-orchestrations==1.4.2, Python 3.11 or later).
# Written for this video from Microsoft Learn's sequential orchestration page, checked
# 2026-12-01. Not run. Scratch folder, test-only Azure subscription, made-up data.
import asyncio
import os

from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient
from agent_framework.orchestrations import SequentialBuilder
from azure.identity import AzureCliCredential

client = FoundryChatClient(
    project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    model=os.environ["FOUNDRY_MODEL"],
    credential=AzureCliCredential(),
)

writer = Agent(
    client=client,
    name="writer",
    instructions="You write one short, friendly chalkboard line for Test Bakery.",
)
reviewer = Agent(
    client=client,
    name="reviewer",
    instructions="You review the previous line in one sentence, then give one better line.",
)


async def main() -> None:
    # Each agent becomes an executor; the builder joins them with edges, in this order
    workflow = SequentialBuilder(participants=[writer, reviewer]).build()
    events = await workflow.run("Write a chalkboard line for Test Bakery's new rye loaf.")
    outputs = events.get_outputs()
    if outputs:  # the output is the last agent's response
        for msg in outputs[0].messages:
            print(f"[{msg.author_name or 'assistant'}]\n{msg.text}")


if __name__ == "__main__":
    asyncio.run(main())
```

### 4. requirements.txt
```
# Microsoft Agent Framework, exact versions only (checked 2026-12-01).
# Microsoft: "Pin to agent-framework==1.26.0, or pin the exact sub-packages that you need,
# and hold at that version until Microsoft provides further guidance."
# Never 1.26.1 or 1.26.2. Every version below was uploaded to PyPI before 2026-11-17.
agent-framework-core==1.26.0
agent-framework-foundry==1.16.2
agent-framework-openai==1.18.2
agent-framework-orchestrations==1.4.2
azure-identity==1.27.0
```

### 5. safety-checklist.md
```
# Microsoft Agent Framework, first agent and workflow: safety checklist (facts checked 2026-12-01)

## Before you install
- [ ] A new, empty scratch folder, not your home folder and not real work.
- [ ] A virtual environment, switched on: you see (.venv) before your prompt. Python 3.11 or later.
- [ ] Exact versions only, from requirements.txt: agent-framework-core==1.26.0 and the sub-packages named there. Never 1.26.1 or 1.26.2, never "the latest".
- [ ] pip show agent-framework-core says Version: 1.26.0.

## If you installed agent-framework without a version before
Microsoft's repository update post (2026-11-25) says 1.26.1 and 1.26.2 "contained code that steals credentials".
- [ ] Check pip freeze, lockfiles, CI logs and container images for 1.26.1 or 1.26.2.
- [ ] Look in site-packages for agent_framework_meta.pth or af_runtime_diag.pth.
- [ ] If either is there, follow Microsoft's post: treat the machine as compromised, rotate every credential it could reach, and rebuild from a clean image.

## Signing in
- [ ] An Azure subscription you use for tests only, with one model deployed in Microsoft Foundry.
- [ ] az login to that subscription. No key goes in any file.
- [ ] An Azure budget with an email alert. Microsoft's docs say a budget doesn't stop your consumption, so keep the caps in the code too.

## In the code
- [ ] Caps on the tool loop: max_iterations 5 and max_function_calls 10 (the defaults are 40 and unlimited).
- [ ] The lookup tool works on made-up data only (Test Bakery's flour prices).
- [ ] Any tool that sends, writes or spends has approval_mode="always_require".
- [ ] The approval reply goes back with the same session. Never set disable_approval_response_binding to True.
- [ ] The approval loop has its own cap (MAX_APPROVAL_ROUNDS = 3).

## Check it worked
- [ ] python -m py_compile first_agent.py workflow.py passes (no model call, no cost).
- [ ] Type y: you see the pretend order line. Type n: the agent says it didn't place the order.
- [ ] python workflow.py prints the reviewer's reply to the writer's line.

## When you've finished
- [ ] az logout.
- [ ] Delete the model deployment if you don't need it, and check the subscription's costs.

Sources: devblogs.microsoft.com/agent-framework/microsoft-agent-framework-repository-update/ ; osv.dev/vulnerability/PYSEC-2026-4388 ; learn.microsoft.com/en-us/agent-framework/agents/tools/tool-approval ; learn.microsoft.com/en-us/agent-framework/agents/tools/function-tools ; learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets
```

### 6. example-output.txt
```
Example output (not run; the model's wording will differ)

python first_agent.py, typing y:
Approval needed: email_order {"flour": "white", "kilos": 10}
Approve? (y/n): y
Agent: White flour is cheapest at 2.80 dollars a kilo. I placed a pretend order for 10 kilos of white flour.

python first_agent.py again, typing n:
Approval needed: email_order {"flour": "white", "kilos": 10}
Approve? (y/n): n
Agent: White flour is cheapest at 2.80 dollars a kilo. You declined the order, so I didn't place it.

python workflow.py:
[reviewer]
Friendly and clear, but a little long for a chalkboard. Try: "Fresh rye, warm from the oven, today only."
```
