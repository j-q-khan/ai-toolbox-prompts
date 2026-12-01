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
