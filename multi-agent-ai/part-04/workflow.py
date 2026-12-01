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
