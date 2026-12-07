# Full code: Claude TradingView: Chart Analysis With the TradingView MCP

This video's files, written 2026-12-06 from TradingView's MCP docs, not run. Education only, not financial advice. The copyable files in `guide/ai-trading-github/part-05/` match these blocks: `chart-questions.md` byte for byte below, and `BUILD-PROMPT.md`, which carries the build prompt above.

### 1. chart-questions.md
```
# Ten chart questions for Claude and TradingView's MCP server (checked 2026-12-06)

Education only, not financial advice. For TradingView's own MCP server (https://mcp.tradingview.com/mcp), on a paid plan. Every tool call counts toward your daily limit: when checked on 2026-12-06 it was 10 a day on Essential, 20 on Plus, 50 on Premium and 500 on Ultimate. The call counts below are estimates: Claude may use more, so ask it to tell you before it starts.

Replace EXCHANGE:TICKER with a symbol you already follow, written as the exchange, a colon and the ticker. A company name alone costs an extra search call.

| # | Question to paste | About how many calls |
|---|---|---|
| 1 | Summarise the daily trend for EXCHANGE:TICKER over the last 3 months, in five lines. | 1 |
| 2 | Give me the technical rating for EXCHANGE:TICKER on the daily timeframe, and explain each part in plain words. | 1 |
| 3 | For EXCHANGE:TICKER on the daily chart, where is the price compared with its 20-, 50- and 200-day moving averages? | 1 |
| 4 | Compare the weekly and the daily technical rating for EXCHANGE:TICKER. Where do they disagree? | 2 |
| 5 | What's on my TradingView watchlists? List the names only. Don't change anything. | 1 |
| 6 | Show me the latest headlines for EXCHANGE:TICKER, and say which ones are about the company itself. | 1 |
| 7 | What's on the economic calendar for the US this week? | 1 |
| 8 | Run TradingView's built-in EMA indicator on EXCHANGE:TICKER, daily, and describe what it shows. | 1 to 2 |
| 9 | What's the exact EXCHANGE:TICKER symbol for the company I name next? (Use this once, then reuse the answer.) | 1 |
| 10 | List the TradingView tools you have, and mark which ones only look and which ones can change my account. Don't call any of them. | 0 |

Ground rules (from TradingView's MCP terms, 2026-12-06):
- It's for you personally. Keep what you get through the MCP Server to yourself: don't publish it, sell it or put it in a report, newsletter or website.
- No automated trading or trading decisions, and never let an AI app place, change or cancel broker orders.
- Don't collect or store the data in a database or a dataset.
- Claude's answers may be wrong or out of date, and they aren't financial advice. Check them on the chart yourself.
- If your AI app has a setting that keeps your chats out of model training, turn it on while the server is connected.
```
