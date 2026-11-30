# Full code: Azure AI Foundry Agent Service: Build Your First AI Agent

The agent quickstart script, written from Microsoft Learn's "Quickstart: Create a prompt agent" (checked 2026-11-30). It was not run for this video; it was only checked with `python -m py_compile`.

### 1. test_bakery_agent.py
```
# test_bakery_agent.py: create a prompt agent in Microsoft Foundry Agent Service and chat with it twice.
# Test only, dummy data. Written from Microsoft Learn's "Quickstart: Create a prompt agent" (checked 2026-11-30); not run for the video.
# To save it: paste into Notepad, set the box called Save as type to All files, save as test_bakery_agent.py.
#   On a Mac: TextEdit, Format, Make Plain Text, then save.
# You need first: Python 3.10 or newer, a model deployed in your Foundry project,
#   Application Insights connected to the project, and the Azure CLI.
# Install once (PowerShell on Windows, Terminal on Mac):  pip install "azure-ai-projects>=2.3.0" azure-identity openai
#   (version 2.x is for the current Foundry portal; 1.x is for the classic portal and mixing them causes errors)
# Sign in once:  az login
# Set two environment variables first (the endpoint is on your project's Home page in the Foundry portal):
#   PowerShell:  $Env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
#                $Env:FOUNDRY_MODEL_DEPLOYMENT = "gpt-5-mini"
#   Mac:         export FOUNDRY_PROJECT_ENDPOINT="https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
#                export FOUNDRY_MODEL_DEPLOYMENT="gpt-5-mini"
#   (use your own deployment's name if it isn't gpt-5-mini)
# Then run:  python test_bakery_agent.py
# Running it again adds a new version of the same agent. If your project's region doesn't offer the
#   Responses API, agents can't run there (see Microsoft's region list). Delete the test agent in the
#   Foundry portal (Build, then Agents) when you're done.
import os
import sys

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition

missing = [n for n in ("FOUNDRY_PROJECT_ENDPOINT", "FOUNDRY_MODEL_DEPLOYMENT") if not os.environ.get(n)]
if missing:
    sys.exit("Set these environment variables first: " + ", ".join(missing))

PROJECT_ENDPOINT = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
MODEL_DEPLOYMENT = os.environ["FOUNDRY_MODEL_DEPLOYMENT"]
AGENT_NAME = "test-bakery-code"   # its own name, so this script never adds a version to the agent you made in the portal
INSTRUCTIONS = "You answer questions for a made-up shop called Test Bakery, in two sentences or fewer."

# Sign-in comes from az login through DefaultAzureCredential: no key in this file.
project = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential(),
)

# Create the agent (or a new version, if it already exists)
agent = project.agents.create_version(
    agent_name=AGENT_NAME,
    definition=PromptAgentDefinition(
        model=MODEL_DEPLOYMENT,
        instructions=INSTRUCTIONS,
    ),
)
print(f"Agent: {agent.name}, version {agent.version}")

# A client bound to the agent, then one conversation for both questions
openai = project.get_openai_client(agent_name=AGENT_NAME)
conversation = openai.conversations.create()
response = openai.responses.create(
    conversation=conversation.id,
    input="What should Test Bakery put on its opening-day sign?",
)
print(response.output_text)

# The follow-up goes into the same conversation, so the agent remembers the first question
response = openai.responses.create(
    conversation=conversation.id,
    input="Make it shorter.",
)
print(response.output_text)
```
