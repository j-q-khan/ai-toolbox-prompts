# Claude build prompt: Qwen API Key and Qwen Cloud: Free Tokens, Prices and Plans

Part 3 of the Qwen 4: Local vs Cloud series. Copy everything below the line into Claude Code or another A.I. assistant that can run commands on your computer, in the folder where you saved `qwen_first_call.py`.

What it does: checks that Python and the OpenAI library are there and that your Qwen Cloud key is set, without ever showing the key, tells you what's missing in plain steps, and then, only if you say yes, runs the first call once.
What you need: a Qwen Cloud account with a pay-as-you-go key made in Singapore (the video shows where), Python, and Claude Code or a similar assistant.
Safety: it never prints, copies or sends your key; it installs nothing without asking; the one call it makes uses your tokens, so it asks first.

---

Use this in Claude Code or any A.I. assistant that can run commands on my computer. Help me make my first call to Qwen 4 Max on Qwen Cloud with the file qwen_first_call.py in this folder. Written from Qwen Cloud's docs, checked 2026-12-11. Nothing here was run for the video.

Steps, in order:
1. Read-only: check that Python 3 is installed (python --version, or python3 --version) and whether the OpenAI library is installed (python -m pip show openai). Tell me what you found.
2. If the OpenAI library is missing, tell me the line from Qwen Cloud's docs, pip install -U openai, and ask before running it. Don't install anything else.
3. Check whether the environment variable DASHSCOPE_API_KEY is set, WITHOUT printing it. Use only a check that prints yes or no and whether it starts with sk-ws- or sk- (pay-as-you-go) or sk-sp- (Token Plan). For example, in Python: import os; k=os.getenv("DASHSCOPE_API_KEY") or ""; print("set" if k else "not set", "token-plan" if k.startswith("sk-sp-") else "pay-as-you-go" if k.startswith("sk-") else "unknown"). Never echo the variable, never write it to a file or a log, and never show it to me in your answer.
4. If it isn't set, tell me to set it myself with the line for my system, from Qwen Cloud's page https://docs.qwencloud.com/api-reference/preparation/export-api-key-env, replacing YOUR_DASHSCOPE_API_KEY with my key, then to open a new terminal:
   - Windows PowerShell: [Environment]::SetEnvironmentVariable("DASHSCOPE_API_KEY", "YOUR_DASHSCOPE_API_KEY", [EnvironmentVariableTarget]::User)
   - Windows CMD: setx DASHSCOPE_API_KEY "YOUR_DASHSCOPE_API_KEY"
   - Mac (zsh): echo "export DASHSCOPE_API_KEY='YOUR_DASHSCOPE_API_KEY'" >> ~/.zshrc then source ~/.zshrc
   - Linux (bash): echo "export DASHSCOPE_API_KEY='YOUR_DASHSCOPE_API_KEY'" >> ~/.bashrc then source ~/.bashrc
   Don't run these for me, and never ask me to paste my key into the chat.
5. If the key starts sk-sp-, tell me it's a Token Plan key: Token Plan is "for interactive use only in coding tools and agent tools" and doesn't use the free quota, so I need a pay-as-you-go key from the API Keys page, made in Singapore. Remind me that the free quota and the prices in step 6 are for a workspace with the International deployment scope (a workspace's scope can't be changed after it's made).
6. Tell me, in one line each, what the call costs, from the price sheet in this folder: Qwen 4 Max (qwen4-max) was $1.5 per million input tokens and $4.5 per million output tokens (Singapore, International, checked 2026-12-11), and new users' free quota for it was listed as 1 million tokens. Suggest I turn on "Free quota only" on the Free Tier page (https://home.qwencloud.com/benefits) first, so calls stop instead of billing when the quota runs out.
7. Ask me: "Run the first call now? It sends one short question to qwen4-max and uses some of your tokens." Only if I say yes, run python qwen_first_call.py once, and show me Qwen's reply.
8. If it fails, explain the error in plain words. The usual causes, from Qwen Cloud's docs: the key was made in another region (a key works only with its own region's link; this file uses Singapore), it's a Token Plan key, the terminal wasn't reopened after setting the variable, or the free quota ran out (with "Free quota only" on, calls are blocked; if payment details were never completed, the docs name the error code AllocationQuota.FreeTierOnly).
Safety: never print, store, upload or repeat the key. Don't change any file except with my OK. Don't run the call more than once without asking.
Output: what you checked, what I need to do (if anything), and Qwen's reply if I said yes.
