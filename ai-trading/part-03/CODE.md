# Full code: Claude Trading Bot: Build a Paper Trading Bot in Python With Alpaca

This video's files, written from Alpaca's alpaca-py docs and the Alpaca MCP server's README (checked 2026-12-06), not run. Education only, not financial advice. Paper trading only. The copyable files in `guide/ai-trading-github/part-03/` match these blocks byte for byte; `BUILD-PROMPT.md` there carries the build prompt above.

### 1. bot.py
```
"""bot.py: a small PAPER trading bot for Alpaca, written for the AI Trading series, Part 3.

Education only, not financial advice. Paper trading (pretend money) only.
Written 2026-12-06 from Alpaca's alpaca-py docs (v0.45.0). Not run for the video.

What it does, once per run:
  1. Refuses to start unless ALPACA_PAPER_TRADE=true, and always connects with paper=True.
  2. Checks the paper account is active and the market is open.
  3. Gets the latest trade price for SYMBOL (the free IEX feed).
  4. Plain rule, not a strategy: if you don't already hold SYMBOL and the price is at or
     under your MAX_PRICE, place ONE paper market order for QTY shares.
  5. Logs the order to trades.log, then reads the order back from Alpaca.

Needs Python 3.11 or newer and: pip install alpaca-py
Keys come from a .env file next to this script (copy .env.example to .env). Never commit .env.
"""

import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from alpaca.data.enums import DataFeed
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockLatestTradeRequest
from alpaca.trading.client import TradingClient
from alpaca.trading.enums import OrderSide, TimeInForce
from alpaca.trading.requests import MarketOrderRequest

HERE = Path(__file__).resolve().parent
LOG_FILE = HERE / "trades.log"
MAX_QTY = 5  # a hard cap, so a typo in .env can't send a big order


def load_env(path):
    """Read KEY=value lines from .env into the environment (no extra package needed)."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def plain(value):
    """Enums print as their value, e.g. "filled", not "OrderStatus.FILLED"."""
    return getattr(value, "value", value)


def setting(name):
    value = os.environ.get(name, "").strip()
    if not value:
        sys.exit(f"Stopped: {name} is empty. Fill it in your .env file (see .env.example).")
    return value


def main():
    load_env(HERE / ".env")

    # Safety first: paper only. The bot never runs against a real-money account.
    if os.environ.get("ALPACA_PAPER_TRADE", "").strip().lower() != "true":
        sys.exit("Stopped: set ALPACA_PAPER_TRADE=true in .env. This bot is for paper trading only.")

    api_key = setting("ALPACA_API_KEY")
    secret_key = setting("ALPACA_SECRET_KEY")
    symbol = setting("SYMBOL").upper()  # a company you already follow: a placeholder, not a pick
    try:
        max_price = float(setting("MAX_PRICE"))
        qty = int(os.environ.get("QTY", "1"))
    except ValueError:
        sys.exit("Stopped: MAX_PRICE must be a number and QTY a whole number.")
    if not 1 <= qty <= MAX_QTY:
        sys.exit(f"Stopped: QTY must be between 1 and {MAX_QTY}.")

    trading = TradingClient(api_key, secret_key, paper=True)  # paper=True: pretend money only
    data = StockHistoricalDataClient(api_key, secret_key)

    # 1. Check the paper account.
    account = trading.get_account()
    print(f"Account status: {plain(account.status)} (paper)")
    if account.trading_blocked:
        sys.exit("Stopped: trading is blocked on this account.")

    # 2. Only trade while the market is open; otherwise a market order would wait for the open.
    clock = trading.get_clock()
    if not clock.is_open:
        sys.exit(f"Market closed. Next open: {clock.next_open}. Nothing to do.")
    print("Market: open")

    # 3. Get the latest price.
    request = StockLatestTradeRequest(symbol_or_symbols=symbol, feed=DataFeed.IEX)
    trades = data.get_stock_latest_trade(request)
    if symbol not in trades:
        sys.exit(f"Stopped: no price found for {symbol}. Check SYMBOL in your .env file.")
    price = float(trades[symbol].price)
    print(f"Latest price for {symbol}: {price:.2f} (IEX feed)")

    # 4. The plain rule: not a strategy, and not meant to make money.
    held = {p.symbol for p in trading.get_all_positions()}
    if symbol in held:
        print(f"Already holding {symbol}. Nothing to do.")
        return
    if price > max_price:
        print(f"Price is over your MAX_PRICE of {max_price:.2f}. Nothing to do.")
        return

    order = trading.submit_order(
        order_data=MarketOrderRequest(
            symbol=symbol,
            qty=qty,
            side=OrderSide.BUY,
            time_in_force=TimeInForce.DAY,
        )
    )
    print(f"Paper order sent: buy {qty} {symbol} at market, id {order.id}")

    # 5. Log it, then read the order back.
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with LOG_FILE.open("a", encoding="utf-8") as log:
        log.write(f"{stamp},{symbol},buy,{qty},{price:.2f},{order.id},paper\n")
    print(f"Logged to {LOG_FILE.name}")

    time.sleep(2)
    check = trading.get_order_by_id(order.id)
    print(f"Order status: {plain(check.status)}, filled {check.filled_qty} of {check.qty}")


if __name__ == "__main__":
    main()
```

### 2. .env.example
```
# .env.example for bot.py (AI Trading series, Part 3). Written 2026-12-06.
# Education only, not financial advice. Paper trading (pretend money) only.
# Copy this file to .env in the same folder, fill it in, and never share or commit .env.
# Add a line ".env" to your .gitignore before your first commit.

# Your PAPER keys from the Alpaca dashboard (switch to the Paper Trading account first).
# The secret is shown only once: save it straight into this file.
ALPACA_API_KEY=
ALPACA_SECRET_KEY=

# Must stay true. bot.py refuses to start without it.
ALPACA_PAPER_TRADE=true

# A company you already follow, as its ticker symbol. A placeholder, not a pick.
SYMBOL=

# The plain rule: buy only if the latest price is at or under this number.
# This is a practice rule to see the parts work, not a strategy.
MAX_PRICE=

# How many shares per paper order (1 to 5).
QTY=1
```
