# Claude build prompt: Claude Trading Bot: Build a Paper Trading Bot in Python With Alpaca

Part 3 of the AI Trading series. Education only, not financial advice. Paper trading (pretend money) only. Copy everything between the two lines (not the Optional section after them) into Claude Code, started with `claude` in a folder that holds your filled-in `.env` (copied from `.env.example`). The finished `bot.py` is in this folder too, if you'd rather compare. Look over what Claude Code shows you before you say yes to anything. Written 2026-12-06 from Alpaca's alpaca-py docs; nothing here was run for the video.

What it builds: bot.py, a small Python script that checks your Alpaca paper account and the market clock, gets the latest price for the symbol you chose, places one paper market order only if you don't already hold it and the price is at or under your MAX_PRICE, logs it to trades.log, and checks the order back by its ID.
What you need: Claude Code (a paid Claude plan: Pro or above, checked 2026-12-06), Python 3.11 or newer, `pip install alpaca-py`, and an Alpaca paper account with paper keys.
Safety: paper only (paper=True, and it refuses to start unless ALPACA_PAPER_TRADE=true); keys stay in .env and are never printed; QTY capped at 5. The rule is a practice rule, not a strategy, and not meant to make money. Your SYMBOL is a placeholder, not a pick.

---

Goal: write a small Python script, bot.py, that places one practice order on my Alpaca PAPER account by one plain rule. It's for learning how the parts fit together. It is not a strategy and isn't meant to make money.
Use only: Python 3.11+, the official alpaca-py SDK (pip install alpaca-py), and the standard library. Don't install anything else, and ask before you run any command.
Settings: read ALPACA_API_KEY, ALPACA_SECRET_KEY, ALPACA_PAPER_TRADE, SYMBOL, MAX_PRICE and QTY from a .env file in this folder (a small built-in reader, no extra package). Never print, log or echo the keys, and don't open .env yourself: ask me if something is missing.
Safety, before anything else: if ALPACA_PAPER_TRADE isn't exactly "true", stop with a clear message. Always build the client with TradingClient(key, secret, paper=True). Never add a way to switch to a real-money account. Cap QTY at 5.
Steps, once per run:
1. Check the paper account (get_account): print its status, and stop if trading is blocked.
2. Check the market clock (get_clock): if the market isn't open, print the next open and stop.
3. Get the latest trade price for SYMBOL with StockHistoricalDataClient and StockLatestTradeRequest, feed=DataFeed.IEX. If no price comes back for SYMBOL, stop with a clear message.
4. The plain rule: if I already hold SYMBOL (get_all_positions), print "Already holding" and stop. If the price is above MAX_PRICE, say so and stop. Otherwise submit one MarketOrderRequest: BUY, QTY shares, TimeInForce.DAY.
5. Append one line to trades.log: UTC time, symbol, side, qty, price, order id, "paper".
6. Wait two seconds, fetch the order with get_order_by_id, and print its status and filled quantity.
Output: bot.py with short comments, then tell me how to run it (python bot.py) and what each printed line means. Don't run it for me.

---

**Optional: Alpaca's MCP server (type this in a terminal yourself; don't paste it into the prompt)**

Optional, the Alpaca MCP server (Alpaca's own, https://github.com/alpacahq/alpaca-mcp-server). Its page warns "This server can place real trades and access your portfolio." Add it with paper keys only, and with ALPACA_PAPER_TRADE=true added to Alpaca's setup line (paper is the default; we set it anyway) and the toolsets limited:

```
claude mcp add alpaca --scope user --transport stdio uvx alpaca-mcp-server \
  --env ALPACA_API_KEY=your_paper_key \
  --env ALPACA_SECRET_KEY=your_paper_secret \
  --env ALPACA_PAPER_TRADE=true \
  --env ALPACA_TOOLSETS=account,trading,stock-data
```

Then type /mcp in Claude Code to check it's connected.
