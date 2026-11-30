# Full code: Azure AI Foundry Tutorial for Beginners: Set Up Microsoft Foundry and Your First Project

The setup checklist from this video, written from Microsoft Learn's quickstart, budgets tutorial, deploy page and playgrounds page, and Microsoft's free account page (checked 2026-11-29). It was written from the docs, not run for this video.

### 1. foundry-setup-checklist.md
```
# Microsoft Foundry setup checklist (facts checked 2026-11-29)

To keep a copy: paste this into Notepad and save it with the box called Save as type set to All files, as foundry-setup-checklist.md. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.
Test only: use made-up names (test-bakery). Never write your key, subscription ID, tenant ID or endpoint in this file.

## 1. Account
- [ ] An Azure account. Microsoft's free account page: "$200 credit" to "explore Azure for up to 30 days"; "We'll never charge you unless you decide to move to pay-as-you-go pricing." It needs a credit or debit card (non-prepaid).
- [ ] Claude later? Microsoft: Claude needs "a paid Azure subscription". Not supported: free trial, student and startup-credit accounts (no active pay-as-you-go billing method), sponsored credit-only subscriptions, Cloud Solution Provider subscriptions, Enterprise Accounts in South Korea.
- [ ] Old names: Azure AI Studio, then Azure AI Foundry, now Microsoft Foundry.

## 2. Budget alert (before any model)
- [ ] Azure portal (portal.azure.com): Subscriptions, your subscription, Budgets, Add.
- [ ] Name, reset period Monthly, an amount (example: 10 dollars), Next.
- [ ] An alert at 90% of the budget, with your email.
- [ ] Remember: budgets alert only. "Resources aren't affected, and your consumption isn't stopped."
- [ ] New subscription: "It might take up to 48 hours before you can use all Cost Management features." Don't deploy a model until the alert is set.
- [ ] Cost data is "typically available within 8-24 hours", so an alert is never instant.

## 3. First project
- [ ] Foundry portal (ai.azure.com): the New Foundry toggle in the top banner is on.
- [ ] First visit: Create a new project in the dropdown. Otherwise: the project name in the upper-left corner, then Create new project.
- [ ] A name (example: test-bakery), then Advanced options.
- [ ] Resource group: create a new one (deleting it later deletes everything in it).
- [ ] Location: the region nearest your team. Certain models are only available in some regions.
- [ ] Create project. The overview page shows your endpoint and key. Treat the key like a password.
- [ ] Old tutorial shows hubs? That's the classic portal. The new portal shows only Foundry projects.
- [ ] Creating a Foundry resource needs a role such as Foundry Account Owner or Foundry Owner on the subscription or resource group.

## 4. First model
- [ ] Build, Catalog, Model Catalog. Search gpt-5-mini. Deploy, Default settings.
- [ ] Note the deployment name (by default, the model's name).
- [ ] Failed? Check the model is available in your region and that you have enough quota (counted in tokens per minute, per model, per region; a token is a small chunk of text). More quota: the quota increase form, or take some from another deployment.

## 5. Playground
- [ ] After deploying, you land on the playground. To get back to it later: Build, Models, your deployment.
- [ ] First prompt: Write a two-line welcome for a made-up shop called Test Bakery.
- [ ] The Code tab shows sample code for this deployment.
- [ ] Compare models (upper-right corner): up to three models, each its own deployment, so watch the budget.

## 6. Teammates and clean up
- [ ] Add a teammate: Manage (top right), Project details, Users tab, Add user, their email, Add. Give them Foundry User: "the minimum permissions needed to build and test".
- [ ] Role names: Microsoft says the Foundry roles "were recently renamed"; you "might still see the previous names", so Foundry User may show as Azure AI User.
- [ ] Finished: in the Azure portal, find your resource group, Delete, confirm. A deleted project can't be recovered.

Sources: learn.microsoft.com/en-us/azure/foundry/tutorials/quickstart-create-foundry-resources ; learn.microsoft.com/en-us/azure/foundry/how-to/navigate-from-classic ; learn.microsoft.com/en-us/azure/foundry/how-to/create-projects ; learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets ; learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/deploy-foundry-models ; learn.microsoft.com/en-us/azure/foundry/concepts/concept-playgrounds ; learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-claude ; azure.microsoft.com/en-us/pricing/purchase-options/azure-account
```
