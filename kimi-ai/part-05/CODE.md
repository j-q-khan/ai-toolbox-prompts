# Full code: Kimi AI Pricing: Free Plan, Plus to Ultra and API Cost per Million Tokens

This video's file, the price sheet, typed from Moonshot AI's API pricing page (https://platform.kimi.ai/docs/pricing/chat) and Anthropic's pricing page (https://platform.claude.com/docs/en/about-claude/pricing), checked 2026-12-31. Each row is the model's name as its maker's pricing page gives it (Moonshot's API names, Anthropic's display names) and its input, cached input and output prices per 1M tokens in US dollars, as the pages give them, plus the batch note, the date checked and whose price it is; the column names are ours. Not run. To save it on Windows: open Notepad, paste the lines, choose File, Save As, set "Save as type" to "All files" and "Encoding" to UTF-8, and name it kimi-prices-2026-12-31.csv, so it doesn't become a .txt file (or copy it, open PowerShell and run: Get-Clipboard | Set-Content -Encoding utf8 "$HOME\Documents\kimi-prices-2026-12-31.csv"). On a Mac: open TextEdit, choose Format, Make Plain Text, paste the lines, save it as kimi-prices-2026-12-31.csv in Documents, and if it asks, choose "Use .csv" (or copy it, open Terminal and run: pbpaste | tee ~/Documents/kimi-prices-2026-12-31.csv). Excel, Numbers or Google Sheets open it as a table, and you can paste it into the prompt with your own usage.

### 1. kimi-prices-2026-12-31.csv
```
model,input_usd_per_1m,cached_input_usd_per_1m,output_usd_per_1m,batch,checked,whose_price
kimi-k3.2-flash,0.30,0.006,1.20,not listed,2026-12-31,Moonshot AI
kimi-k3.1-pro,2.00,0.20,10.00,60% of standard,2026-12-31,Moonshot AI
kimi-k3.1-pro-highspeed,4.00,0.20,20.00,not listed,2026-12-31,Moonshot AI
kimi-k3,3.00,0.30,15.00,60% of standard,2026-12-31,Moonshot AI
Claude Sonnet 5.6,2,0.10,10,see Anthropic's page,2026-12-31,Anthropic
Claude Opus 5.6,4,0.20,20,see Anthropic's page,2026-12-31,Anthropic
```
