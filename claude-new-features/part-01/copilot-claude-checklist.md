# Claude in Copilot: a checklist (plan, model, admin setting, credits)

Checked 2026-12-15, from GitHub's and Microsoft's own pages (links on every line). These change often, so open the page if something here doesn't match what you see. Written from the docs; nothing here was signed in to or switched on for this video.

## GitHub Copilot

### 1. Plan: does it list Claude?
Source: https://docs.github.com/en/copilot/get-started/plans
- [ ] **Copilot Free or Copilot Student:** "access to models is available through auto model selection only". You can't pick Claude by hand. To pick it, you need a paid plan.
- [ ] **Copilot Pro** (was $10 USD a month on 2026-12-15): Claude Haiku 4.5, Haiku 5.5, Sonnet 4.6 (annual plans only, see step 4), Sonnet 5, Sonnet 5.5. Not Opus 5.5, not Fable.
- [ ] **Copilot Pro+** (was $39 USD a month): every Claude model GitHub lists.
- [ ] **Copilot Max** (was $100 USD a month), **Business** (was $19 USD per granted seat per month) and **Enterprise** (was $39 USD per granted seat per month): Haiku 4.5 and 5.5, Opus 5.5, Fable 5, 5.1 and 5.2, Sonnet 5 and 5.5.
- [ ] "Feature and model availability is subject to administrator policies and spending controls." On Business and Enterprise, the admin's settings (step 3) decide the final list.

### 2. Model: pick Claude
Source: https://docs.github.com/en/copilot/how-tos/use-ai-models/change-the-chat-model and https://docs.github.com/en/copilot/how-tos/copilot-on-github/chat-with-copilot/chat-in-github
- [ ] **VS Code:** "Open Copilot Chat by clicking the chat icon in the title bar of Visual Studio Code." Then "At the bottom of the chat view, select the CURRENT-MODEL dropdown menu, then click the AI model of your choice."
- [ ] **GitHub's website:** "At the bottom of Copilot, select the CURRENT-MODEL dropdown menu, then click the AI model of your choice."
- [ ] The chat model doesn't change the model for inline suggestions (the code suggestions as you type).
- [ ] **On Copilot Business:** "your organization must grant members the ability to switch to a different model."
- [ ] Compare models: on GitHub's website, "regenerate a response using a different model by clicking the retry icon" under the answer; "You can switch between responses to compare results."
- [ ] Which Claude for which job, in Anthropic's words (https://platform.claude.com/docs/en/about-claude/models/overview): Sonnet 5.5 "The best combination of speed and intelligence"; Haiku 5.5 "For high-volume, latency-sensitive tasks"; Opus 5.5 "For long-running agentic coding and knowledge work"; Fable 5.2 "For demanding reasoning and long-horizon agentic work".

### 3. Admin setting (Copilot Business and Enterprise)
Source: https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-organization/manage-default-models and https://docs.github.com/en/copilot/reference/ai-models/supported-models
- [ ] Organization → **Settings** → sidebar "Code, planning, and automation" → **Copilot** → **Models**.
- [ ] Next to each Claude model, choose **Enabled** (available to members) or **Disabled**.
- [ ] Models marked **Delegate to Default Policy** follow the **Default availability for released models** policy on the same page.
- [ ] **Fable 5, 5.1 and 5.2** are disabled by default "regardless of your "Default availability" policy setting", as "Models that are not covered by GitHub's data retention agreement". Turn each on by hand if you want it. GitHub's footnote: "Anthropic retains data, including prompts and outputs, by default to operate safety classifiers that detect harmful use."
- [ ] A shield icon next to Enabled or Disabled: "The enterprise owner has enforced this setting." Ask the enterprise owner.
- [ ] The Claude coding agent: "The Anthropic Claude coding agent is currently in public preview." It's switched on by the setting **Allow Claude coding agent** (it installs the `anthropic code agent` GitHub App) in your account settings or organization policies, and it uses "GitHub Actions minutes and AI credits". Source: https://docs.github.com/en/copilot/concepts/agent-capabilities/about-agents/about-third-party-coding-agents

### 4. Claude missing from the list?
Source: https://docs.github.com/en/copilot/reference/ai-models/supported-models
- [ ] **Retired:** Claude Opus 4.8 and Claude Opus 5 on 2026-11-16; Claude Sonnet 4.6 on 2026-09-01. GitHub suggests "Latest Claude Opus model" / "Latest Claude Sonnet model" (Opus 5.5, Sonnet 5.5 on 2026-12-15).
- [ ] Exception: "Claude Sonnet 4.6 was retired on September 1, 2026, but remains available to individual Copilot subscribers on annual Copilot Pro and Copilot Pro+ plans." "Claude Opus 4.8 was retired on November 16, 2026, but remains available to individual Copilot subscribers on annual plans."
- [ ] **Not on your plan:** Free and Student are Auto only; Pro has no Opus 5.5 or Fable (step 1).
- [ ] **Turned off by the admin:** step 3, including Fable still at its default (off).
- [ ] **Old editor:** "Some Copilot models require minimum versions of supported IDEs". The page's table listed VS Code v1.124 for Claude Sonnet 5 and Claude Fable 5 on 2026-12-15. Update VS Code and the Copilot extension.

### 5. Credits: how your Claude use is counted
Sources: https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing , https://docs.github.com/en/copilot/how-tos/manage-and-track-spending/prepare-for-usage-based-billing , https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing
- [ ] Since June 1, 2026, use is billed in credits: "1 AI credit = $0.01 USD". Each model is priced per token (a token is a small piece of text).
- [ ] Claude prices in Copilot were, per million tokens (input / output), on 2026-12-15: Haiku 5.5 $0.10 / $0.50; Sonnet 5.5 $2 / $10; Opus 5.5 $4 / $20; Fable 5.2 $8 / $40. "Switching to a less expensive model is one way to extend your usage allowance."
- [ ] Monthly credits were, on 2026-12-15: Pro 1,500 (1,000 base + 500 flex); Pro+ 7,000 (3,900 base + 3,100 flex); GitHub says the flex allotment "is a variable part of your included usage", so it can change; Max 20,000; Business 1,900 and Enterprise 3,900 per user, pooled across the organization. Free and Student: "an allowance of AI credits" (no number given).
- [ ] "Code completions and next edit suggestions are not billed in AI credits. They remain unlimited for all paid Copilot plans".
- [ ] Out of credits on a personal plan: upgrade ("The upgrade cost is only the price difference"), set a budget for additional usage, or wait for the reset at 00:00 UTC on the first day of the month.
- [ ] Out of credits on Business or Enterprise: "additional usage is enabled by default". To stop extra spending, an admin turns off the **AI credits paid usage** policy; then, once the pooled credits run out, "Usage is blocked until the next billing cycle". Users see a banner to request more budget from the admin.

## Microsoft 365 Copilot

### 6. Plan and admin setting
Sources: https://learn.microsoft.com/en-us/copilot/implement/connect-to-ai-subprocessor (updated 2026-12-12) and https://learn.microsoft.com/en-us/copilot/implement/copilot-anthropic-apps
- [ ] "Microsoft enables Claude models on by default for most customers in commercial cloud." Copilot Studio's table lists the Anthropic setting as on by default "Yes, except in the EU/EFTA and the United Kingdom" (https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-model-availability).
- [ ] Admin (AI Administrator or Global Administrator role): Microsoft 365 admin center → **Copilot** → **Settings** → **View all** → **AI providers operating as Microsoft subprocessors** → under **Available subprocessors for your organization**, **Anthropic** → under **Choose which users can access Anthropic models**, pick who → **Save**.
- [ ] Since December 9, 2026 the choices are **All users**, **No users** and **Specific users and groups**. Tenants that had made no choice were set to All users.
- [ ] "Anthropic models with Data Retention (such as Fable 5.0) have additional controls in the Microsoft 365 admin center and are off by default for all scenarios."
- [ ] Copilot Studio: the Power Platform admin also has to allow the provider per environment ("Turning on a provider's setting in the Microsoft 365 admin center doesn't automatically make its models available in Copilot Studio.").
- [ ] Not available: "Claude models aren't available for federal customers in GCC or for any customers in GCC High and Department of Defense (DoD) environments."

### 7. Pick Claude as a user
Sources: https://support.microsoft.com/en-us/microsoft-365-copilot/use-claude-with-researcher-in-microsoft-365-copilot , https://support.microsoft.com/en-US/Excel/choose-your-model-when-editing-with-copilot-in-excel
- [ ] **Researcher:** "Sign in to the Microsoft Copilot app and select Researcher under Agents in Chat." Then "Select Claude from the model dropdown and enter your prompt." "You must have a Microsoft Copilot license to use model choice in the Microsoft Copilot app (desktop and web app only)."
- [ ] Researcher "is currently available to Microsoft 365 Premium and Pro subscribers and to Microsoft 365 business and enterprise users with a Microsoft 365 Copilot add-on license." The same page says "Your admin must first allow access to Anthropic AI models in the Microsoft 365 admin center"; it doesn't say whether a personal Premium or Pro subscriber, who has no admin, gets Claude. Every other Microsoft Claude page checked describes work accounts (tenants) only.
- [ ] **Excel:** "use the model picker menu in the upper-left corner of the Copilot in Excel pane. By default, the model picker is set to Auto". "Your model choice applies only to the active session."
- [ ] **Copilot Studio:** "creators must select the model during agent creation."

### 8. Claude missing in Microsoft 365?
- [ ] The admin chose **No users**, or **Specific users and groups** without you (step 6).
- [ ] No Microsoft Copilot license for model choice (step 7).
- [ ] A government or sovereign cloud (step 6).
- [ ] A personal (home) Microsoft account: the Microsoft pages checked on 2026-12-15 describe Claude only for work accounts with an admin. The Researcher page names Premium and Pro subscribers for Researcher itself, but doesn't say they get Claude, so check what your own app shows.

## Related videos
- Claude Code vs GitHub Copilot: https://youtu.be/9bDMNXg_F8Q
- Microsoft Copilot vs ChatGPT vs Claude for Work: https://youtu.be/y10mt0lv3fo
