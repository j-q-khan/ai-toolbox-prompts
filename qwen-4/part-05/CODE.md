# Full code: Local AI vs Cloud AI: Qwen 4 on Your PC or in the Cloud?

This video's files, written from the makers' docs (checked 2026-12-11), not run. Also in `guide/qwen-4-github/part-05/`: `qwen-local-vs-cloud-cost-worksheet.csv` (open it in Excel, Google Sheets or LibreOffice; type your numbers in the empty cells of column B; every total is a formula, no results of ours) and `litellm-config.yaml`.

### 1. qwen-local-vs-cloud-cost-worksheet.csv
```
Item,Your number or the formula,Where it comes from
"Qwen 4 local vs cloud cost worksheet. Type your own numbers in the empty cells of column B (rows marked YOUR NUMBER). Cloud prices are Qwen Cloud's list prices as checked on 11 December 2026; check them again before you rely on them. This sheet has no results of ours: every total is a formula on your numbers.",,
CLOUD (Qwen Cloud),,
Input tokens a month: what you send (YOUR NUMBER),,"A guess to start. Swap in real counts once you have them."
Output tokens a month: what the model writes back (YOUR NUMBER),,A guess to start. Then real counts.
"qwen4-35b-a3b, USD per million input tokens",0.06,"Qwen Cloud model prices, Singapore tab, International scope, 0-1M tier, checked 2026-12-11: https://docs.qwencloud.com/developer-guides/getting-started/model-prices"
"qwen4-35b-a3b, USD per million output tokens",0.36,Same page and date
"qwen4-max, USD per million input tokens",1.5,Same page and date
"qwen4-max, USD per million output tokens",4.5,Same page and date
"Cloud a month with qwen4-35b-a3b, USD",=B4/1000000*B6+B5/1000000*B7,Formula: input tokens / 1 million x input price + output tokens / 1 million x output price
"Cloud a month with qwen4-max, USD",=B4/1000000*B8+B5/1000000*B9,Same formula with qwen4-max's prices
"New users' free quota (Qwen Cloud's words: typically 1,000,000 tokens a model, typically valid for 90 days, Singapore only) is not taken off here.",,https://docs.qwencloud.com/resources/free-quota
LOCAL (your own computer),,
Watts your computer draws while the model is working (YOUR NUMBER),,"Your number: a plug-in power meter, or your computer's and graphics card's specs. We give no figure."
Hours a day the model is working (YOUR NUMBER),,Your number
Days a month (YOUR NUMBER),,Your number
Electricity price per kWh in your currency (YOUR NUMBER),,Your electricity bill
"Electricity a month, your currency",=B14/1000*B15*B16*B17,Formula: watts / 1000 x hours a day x days x price per kWh
New hardware you would buy for this (YOUR NUMBER; 0 if you already have it),,Your number
Months you will spread that cost over (YOUR NUMBER; 1 or more),,Your number
"Hardware a month, your currency","=IF(B20>0,B19/B20,0)",Formula: hardware cost / months (0 if months is empty)
"Local a month, your currency",=B18+B21,Formula: electricity + hardware share
"Note: cloud totals are in US dollars and local totals in your currency. If everything lands in column A, import the file and choose comma as the separator (Excel: Data > From Text/CSV).",,
```

### 2. litellm-config.yaml
```
# One setup for local and cloud Qwen 4, written from LiteLLM's and Qwen Cloud's docs, checked 2026-12-11. Not run for the video.
# Local: Qwen 4 in Ollama on your own computer (ollama run qwen4 first). Cloud: Qwen 4 Max on Qwen Cloud, Singapore.
# Your Qwen Cloud key stays in the DASHSCOPE_API_KEY environment variable, never in this file.
# Start it with: litellm --config litellm-config.yaml   (install: uv tool install 'litellm[proxy]')
# Your apps then call one link, http://0.0.0.0:4000, and pick qwen4-local or qwen4-max-cloud by name.
model_list:
  - model_name: qwen4-local
    litellm_params:
      model: ollama_chat/qwen4
      api_base: http://localhost:11434
  - model_name: qwen4-max-cloud
    litellm_params:
      model: openai/qwen4-max
      api_base: https://ap-southeast-1.maas.qwencloudapi.com/compatible-mode/v1
      api_key: os.environ/DASHSCOPE_API_KEY
```
