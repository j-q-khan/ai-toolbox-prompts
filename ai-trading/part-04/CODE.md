# Full code: AI Trading on GitHub: 10 Open-Source Trading Repos Worth Knowing

This video's files, written 2026-12-06 from each repo's own GitHub page and the GitHub API, not run. Education only, not financial advice. The copyable files in `guide/ai-trading-github/part-04/` match these blocks: `repos.md` byte for byte below, and `BUILD-PROMPT.md`, which carries the build prompt above.

### 1. repos.md
```
# AI trading on GitHub: 10 open-source trading repos (checked 2026-12-06)

Education only, not financial advice. No star counts, no results, no picks. Every repo here is untrusted code: check it, run it in a scratch folder or a Docker container with dummy data, and give it paper keys only. Licences are as GitHub and each repo's LICENSE file showed them on 2026-12-06; check again before you rely on one.

| # | Repo | Job | Licence | What it's for | Who it suits | The catch |
|---|---|---|---|---|---|---|
| 1 | [QuantConnect/Lean](https://github.com/QuantConnect/Lean) | Test rules on old prices | Apache-2.0 | "Lean Algorithmic Trading Engine"; rules in Python or C#, with a command-line tool for backtests | One tool from the first test through to a broker | A lot to learn; last GitHub release 2017, though the code was still changing on 2026-12-05 |
| 2 | [stefan-jansen/zipline-reloaded](https://github.com/stefan-jansen/zipline-reloaded) | Test rules on old prices | Apache-2.0 | "a Pythonic event-driven system for backtesting"; carries on the original zipline | Python learners who want a classic backtester | Maintenance mode: "bug, security and compatibility fixes"; new features go to ML4T Backtest |
| 3 | [nautechsystems/nautilus_trader](https://github.com/nautechsystems/nautilus_trader) | Test rules on old prices | LGPL-3.0 | An engine built in Rust, strategies in Python; the same strategy code for a backtest and, later, a broker | Experienced developers | Its own docs: real trading brings timing and connection behaviour "a simulation may not reproduce" |
| 4 | [microsoft/qlib](https://github.com/microsoft/qlib) | AI research | MIT | "an AI-oriented Quant investment platform": data, machine-learning models, backtests | Data scientists who want the whole pipeline | A coming change limits loading saved models until you mark them trusted (trusted=True) |
| 5 | [AI4Finance-Foundation/FinRL](https://github.com/AI4Finance-Foundation/FinRL) | AI research | MIT | Financial reinforcement learning: programs learn by trial and error in a simulated market | Students and researchers ("for academic purposes") | New users building trading systems are pointed to FinRL-X; the FinRL name and logo are trademarks the licence doesn't cover |
| 6 | [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) | AI agents, no trades | Apache-2.0 | "Towards Agentic Finance Research": a research agent in the terminal; "it does not place trades" | Anyone who wants a research helper; works with Anthropic's models | The quick start asks for a Tauric key and installs by piping a downloaded script into the shell |
| 7 | [virattt/ai-hedge-fund](https://github.com/virattt/ai-hedge-fund) | AI agents, no trades | MIT | A "proof of concept": AI investor agents reach a decision you approve, in a paper mode with fake money | Learners watching how agents decide | The name. "educational and research purposes only"; "the system does not actually make any trades" |
| 8 | [alpacahq/alpaca-py](https://github.com/alpacahq/alpaca-py) | Broker and data | Apache-2.0 | "The Official Python SDK for Alpaca API"; Alpaca has a paper trading account | Beginners writing a first bot (Part 3 of this series) | paper=True is what keeps your code on pretend money; check it every time |
| 9 | [ib-api-reloaded/ib_async](https://github.com/ib-api-reloaded/ib_async) | Broker and data | BSD-2-Clause | Python for Interactive Brokers, through TWS or IB Gateway; "not affiliated with Interactive Brokers" | People who already have an Interactive Brokers account | From December 2026, IBKR requires TWS or IB Gateway 10.51 or later; only ib_async 3.x supports it |
| 10 | [ranaroussi/yfinance](https://github.com/ranaroussi/yfinance) | Broker and data | Apache-2.0 | Downloads market data from Yahoo Finance into Python | Learners and quick experiments | "not affiliated, endorsed, or vetted by Yahoo"; Yahoo's API is "intended for personal use only" |

Checked and left out on 2026-12-06: OpenBB (its repository address and licence couldn't be confirmed that day), backtrader (no push since 2024-08), ib_insync (archived; replaced by ib_async), and tools that aren't open source or that trade crypto only.

Before you run any of them:
1. Check who publishes it, its licence and when it last changed, on its main GitHub page.
2. Run it in a scratch folder or a Docker container, with none of your own files inside and dummy data.
3. Paper keys only, never keys to a real-money account. Some apps save keys to a file in your home folder.
4. Slow down at any install line that downloads a script and runs it in one go.
5. The BUILD-PROMPT.md in this folder asks Claude Code to check a repo as text, without running it.
```
