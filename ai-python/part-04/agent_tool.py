# agent_tool.py: an agent with one made-up tool, on your own computer.
# Checked 2026-12-05. Before you run it: the Ollama app installed and
# running, ollama pull gemma4, and pip install -U ollama.
# The price list is made up for practice: no real shop, no real prices.
from ollama import chat

# Test Bakery's made-up price list
PRICES = {"coffee": "$2.50", "croissant": "$3.00", "bagel": "$1.75"}


def get_price(item: str) -> str:
    """Look up the price of one item on Test Bakery's price list.

    Args:
      item: The name of the item, for example coffee
    """
    return PRICES.get(item.strip().lower(), "not on the price list")


question = input("Ask the bakery agent: ")
messages = [{"role": "user", "content": question}]

# 1. Send the question with the tool. The model may ask to use it.
response = chat("gemma4", messages=messages, tools=[get_price])
messages.append(response.message)

# 2. Your code runs the tool, and 3. adds the result to the messages.
for call in response.message.tool_calls or []:
    if call.function.name == "get_price":
        result = get_price(**call.function.arguments)
        messages.append({"role": "tool", "content": str(result),
                         "tool_name": call.function.name})

# 4. Send it all back for the final answer (when a tool was used).
if response.message.tool_calls:
    response = chat("gemma4", messages=messages, tools=[get_price])

print("Agent says:", response.message.content)
