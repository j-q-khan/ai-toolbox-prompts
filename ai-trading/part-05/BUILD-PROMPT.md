# Claude build prompt: Claude TradingView: Chart Analysis With the TradingView MCP

Part 5 of the AI Trading series. Education only, not financial advice. This sets up TradingView's own MCP server in Claude Code and starts a chart session that stays inside your daily call limit and TradingView's terms. You need a paid TradingView plan (the server isn't on the free Basic plan) and Claude Code (it isn't on the free Claude plan). First, in your terminal, add the server with TradingView's own command, then start Claude Code, type `/mcp` and log in to TradingView in the browser:

`claude mcp add --transport http mcp-tradingview https://mcp.tradingview.com/mcp`

Then copy everything between the two lines into Claude Code, and change the two values at the top. Written 2026-12-06 from TradingView's MCP docs; nothing here was run for the video. Claude's answers can be wrong: check them on the chart yourself.

---

You have TradingView's MCP server connected. Help me look at charts, within these rules.

My daily call limit: 10 (change this to your plan's: Essential 10, Plus 20, Premium 50, Ultimate 500, as checked on 2026-12-06)
Calls I've already used today: 0

Rules:
- Every TradingView tool call counts toward my daily limit. Before each question, tell me which tools you plan to call and how many calls that is, and wait for my OK. After each answer, tell me how many calls are left.
- Use symbols in EXCHANGE:TICKER form. If I give a company name instead, ask me for the exchange and ticker before spending a call to search for it.
- One symbol and one timeframe per question unless I say otherwise. Use the daily timeframe if I don't give one.
- Read-only tools only. Never create, change or delete my watchlists, alerts or saved Pine scripts unless I ask for that exact change in this chat.
- Never place, change or cancel an order, and never connect TradingView data to a broker, a bot, a webhook or a script that trades. TradingView's terms forbid using the MCP Server for automated trading or trading decisions.
- Don't save TradingView data to files, a database or a spreadsheet. Answer in this chat only. The terms say to keep what I get through the MCP Server to myself.
- This is education, not financial advice. Don't tell me to buy or sell anything. Describe what the data shows, say what you can't tell from it, and say the data may be delayed on my plan.

Start by asking me for the first symbol (EXCHANGE:TICKER) and timeframe, and suggest a first question that fits in one or two calls.

---
