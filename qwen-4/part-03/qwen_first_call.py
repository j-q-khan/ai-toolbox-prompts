"""Your first call to Qwen 4 Max on Qwen Cloud, from Python.

Part 3 of the Qwen 4: Local vs Cloud series. Written from Qwen Cloud's own quickstart
(https://docs.qwencloud.com/developer-guides/text-generation/quickstart), checked 11 December 2026.
Not run for the video: any output you saw on screen was labelled "Example output".

Before you run it:
  1. Install the OpenAI Python library (Qwen Cloud's docs: "pip install -U openai").
  2. Create a PAY-AS-YOU-GO key in the Singapore region (API Keys page -> Create API key -> Generate Key).
     Use a workspace whose deployment scope is International: on Qwen Cloud's price page, the free quota and the
     $1.5 / $4.5 price for qwen4-max are on Singapore's International row (Global: $1.413 / $4.24, no free quota).
     A workspace's scope "cannot be changed" after the workspace is created.
     The free quota needs a pay-as-you-go key: a Token Plan key (it starts sk-sp-) uses plan Credits, not
     the free quota, and Token Plan is "for interactive use only in coding tools and agent tools".
  3. Put the key in an environment variable called DASHSCOPE_API_KEY. These lines are copied from Qwen Cloud's
     page "Configure your API key" (https://docs.qwencloud.com/api-reference/preparation/export-api-key-env).
     Replace YOUR_DASHSCOPE_API_KEY with your key, run the line once, then open a NEW terminal window.
       Windows (PowerShell):
         [Environment]::SetEnvironmentVariable("DASHSCOPE_API_KEY", "YOUR_DASHSCOPE_API_KEY", [EnvironmentVariableTarget]::User)
       Windows (CMD):
         setx DASHSCOPE_API_KEY "YOUR_DASHSCOPE_API_KEY"
       Mac (zsh, the default shell):
         echo "export DASHSCOPE_API_KEY='YOUR_DASHSCOPE_API_KEY'" >> ~/.zshrc
         source ~/.zshrc
       Linux (bash):
         echo "export DASHSCOPE_API_KEY='YOUR_DASHSCOPE_API_KEY'" >> ~/.bashrc
         source ~/.bashrc
     The line keeps your key in a file on your own computer (your user settings, ~/.zshrc or ~/.bashrc).
     Never paste it into this script, a chat, or a screenshot.
  4. Run:  python qwen_first_call.py

The key never goes in this file, and this script never prints it.
A key made in one region works only with that region's link (base_url). This file uses Singapore.
Each call uses tokens: free quota first, then pay-as-you-go. To stop at the free quota, turn on
"Free quota only" on the Free Tier page (https://home.qwencloud.com/benefits).
"""
import os
import sys

from openai import OpenAI

api_key = os.getenv("DASHSCOPE_API_KEY")
if not api_key:
    sys.exit("DASHSCOPE_API_KEY isn't set. Set it (step 3 at the top of this file), open a new terminal, and try again.")

client = OpenAI(
    api_key=api_key,
    # Singapore (ap-southeast-1): the only region with the free quota.
    base_url="https://ap-southeast-1.maas.qwencloudapi.com/compatible-mode/v1",
)

try:
    completion = client.chat.completions.create(
        model="qwen4-max",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "In two sentences, what is a token in an AI model?"},
        ],
    )
    print(completion.choices[0].message.content)
except Exception as e:
    print(f"Error message: {e}")
    print("Check: a pay-as-you-go key (not sk-sp-), created in Singapore, and a new terminal after setting it.")
