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
