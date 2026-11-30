# Full code: Azure AI Foundry Models: The Model Catalog and Claude in Microsoft Foundry

The model and region checklist and a short Python test file, written from Microsoft Learn's Claude pages and Anthropic's Claude in Microsoft Foundry guide (checked 2026-11-29). Neither was run for this video.

### 1. claude-foundry-model-region-checklist.md
```
# Claude in Microsoft Foundry: model and region checklist (facts checked 2026-11-29)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files, as claude-foundry-model-region-checklist.md. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.
Test only: use made-up names (test-bakery-claude). Never write your key, subscription ID, tenant ID or endpoint in this file.

## 1. Pick from the catalog
- [ ] Foundry portal (ai.azure.com), New Foundry toggle on: Build, Catalog, Model Catalog.
- [ ] Filters: Collections (who made it), Region, Deployment options, Lifecycle (Preview or Generally available).
- [ ] Preview models come without a service-level agreement; Microsoft doesn't recommend them for production.
- [ ] Model card: Quick facts, then the Details, Deployments, Benchmarks and License tabs. View leaderboard and Compare models put models side by side.
- [ ] Sold by Azure (includes all Azure OpenAI models): hosted, sold and supported by Microsoft, billed through your Azure subscription.
- [ ] Partners and community (Claude is one): Non-Microsoft Products, billed through Azure Marketplace; the maker sets the price and licence terms.

## 2. Deployment type
- [ ] Start with Global Standard (Microsoft: newest models first, lowest price, most regions; processed in any Azure region).
- [ ] Need processing kept in one zone? Data Zone Standard. For Claude: United States zone only, Hosted on Azure models only.
- [ ] Provisioned (reserved capacity) is for big, steady workloads; skip it on day one.

## 3. Claude rule 1: billing
- [ ] A paid Azure subscription with an active pay-as-you-go billing method, with a billing account in a country or region where Anthropic offers the models.
- [ ] Not supported: free trial, student and startup-credit accounts; Cloud Solution Provider subscriptions; sponsored subscriptions that only use Azure credits; Enterprise Accounts in South Korea.
- [ ] Microsoft's note on sponsored subscriptions: "If you have an account with a credit card on file, the credit card will be charged instead of Azure Credits."

## 4. Claude rule 2: region
- [ ] Your project and its resource must be in a region that offers the model.
- [ ] Global Standard, most Claude models: centralus, eastus, eastus2, northcentralus, southcentralus, westcentralus, westus, westus3, swedencentral. Check your model's row: not every model is in every region.
- [ ] Fable models (preview, Hosted on Anthropic): eastus2 and swedencentral only.
- [ ] On 2026-11-29, Microsoft's Global Standard table listed Sonnet 5.5 and Haiku 5.5 as version 1 (Hosted on Anthropic) only; their version 2 rows were under Data Zone Standard (US). Check the table before you pick Global with version 2 for those two.
- [ ] Data Zone Standard (US): Hosted on Azure models, US regions only.
- [ ] No Claude region in Asia Pacific, the Middle East or Africa. Project elsewhere? Make a new one in a listed region.

## 5. Claude rule 3: role
- [ ] Contributor or Owner role on the resource group. Not yours? Ask whoever set up the Azure account.

## 6. Claude rule 4: hosting
- [ ] Version 2, Hosted on Azure (default; Anthropic recommends it for most workloads): Claude Opus 5.5, Opus 5, Opus 4.8, Sonnet 5.5, Sonnet 5, Haiku 5.5, Haiku 4.5.
- [ ] Version 1, Hosted on Anthropic (outside Azure): more models, Fable included, and features not offered on Azure hosting (code execution, Files API, Agent Skills, programmatic tool calling, newer web search and web fetch versions).

## 7. Deploy
- [ ] Model Catalog, search Claude, open the model card (opens on Hosted on Azure when both exist).
- [ ] Deploy, Custom settings. Look over the Azure Marketplace terms, pick an industry, Agree and Proceed.
- [ ] Model version: 2: Hosted on Azure. Deployment name: starts as the model name; it can't be changed later, so name it for the job now (example: test-bakery-claude). You can make more than one deployment of the same model under different names.
- [ ] Region scope: Global (or Data Zone, US, Hosted on Azure only). Deploy.
- [ ] You land in the playground. The Details tab shows the status Succeeded.
- [ ] Failed with "Subscription eligibility"? Check pay-as-you-go billing and a supported billing country. "Region not available"? See rule 2.

## 8. After deploying
- [ ] Endpoint and key: Build, Models, your deployment, Details tab: Target URI and Key (Anthropic's guide). Treat the key like a password.
- [ ] Endpoint pattern: https://YOUR-RESOURCE.services.ai.azure.com/anthropic/v1/messages. The model setting takes your deployment name.
- [ ] Keyless option: Microsoft Entra ID sign-in instead of a key (see the Claude deployment guide).
- [ ] Safety: "Foundry doesn't provide built-in content filtering for Claude models at deployment time." Set up your own safety checks.
- [ ] Bill: Claude Consumption Units through Azure Marketplace, metered hourly, invoiced monthly; one line on your Azure invoice; per-model detail on Foundry's Monitor tab.

Sources: learn.microsoft.com/en-us/azure/foundry/concepts/foundry-models-overview ; learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure ; learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-from-partners ; learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types ; learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models ; learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-claude ; learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models-billing ; platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry
```

### 2. claude_foundry_hello.py
```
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
```
