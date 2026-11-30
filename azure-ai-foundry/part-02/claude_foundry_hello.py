# claude_foundry_hello.py: send one test message to your Claude deployment in Microsoft Foundry.
# Test only, dummy data. Written from Anthropic's "Claude in Microsoft Foundry" guide (checked 2026-11-29); not run for the video.
# To save it: paste into Notepad, set the box called Save as type to All files, save as claude_foundry_hello.py.
#   On a Mac: TextEdit, Format, Make Plain Text, then save.
# Install Anthropic's library once (PowerShell on Windows, Terminal on Mac):  pip install -U anthropic
# Set three environment variables first (never type the key into this file):
#   PowerShell:  $Env:ANTHROPIC_FOUNDRY_API_KEY = "your key from the Details tab"
#                $Env:ANTHROPIC_FOUNDRY_RESOURCE = "YOUR-RESOURCE"
#                $Env:FOUNDRY_DEPLOYMENT = "test-bakery-claude"
#   Mac:         export ANTHROPIC_FOUNDRY_API_KEY="your key from the Details tab"
#                export ANTHROPIC_FOUNDRY_RESOURCE="YOUR-RESOURCE"
#                export FOUNDRY_DEPLOYMENT="test-bakery-claude"
# Then run:  python claude_foundry_hello.py
import os
import sys

from anthropic import AnthropicFoundry

missing = [n for n in ("ANTHROPIC_FOUNDRY_API_KEY", "ANTHROPIC_FOUNDRY_RESOURCE", "FOUNDRY_DEPLOYMENT") if not os.environ.get(n)]
if missing:
    sys.exit("Set these environment variables first: " + ", ".join(missing))

# Key and resource name come from the environment variables set above, as in Anthropic's sample.
client = AnthropicFoundry(
    api_key=os.environ["ANTHROPIC_FOUNDRY_API_KEY"],
    resource=os.environ["ANTHROPIC_FOUNDRY_RESOURCE"],
)

message = client.messages.create(
    # your deployment name, not the model ID
    model=os.environ["FOUNDRY_DEPLOYMENT"],
    max_tokens=1024,
    messages=[{"role": "user", "content": "Write a two-line welcome for a made-up shop called Test Bakery."}],
)
# Adaptive thinking may add a thinking block first, so print only the text blocks.
print("".join(block.text for block in message.content if block.type == "text"))
