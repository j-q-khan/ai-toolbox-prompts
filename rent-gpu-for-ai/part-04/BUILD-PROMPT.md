# Build prompt: work out your own rent-or-buy break-even (Rent a GPU for AI, Part 4)

Paste everything below the line into Claude Code or another assistant that can run commands on your computer. It asks you for your own numbers (you read the prices off the pages yourself), works out the break-even and writes a dated table next to the calculator. It fetches nothing, rents nothing, buys nothing and never asks for a key.

---

Use this in Claude Code or any A.I. assistant that can run commands on my computer. Written from the pages in the calculator file's Sources, checked 2026-12-13. Nothing here was run for the video.

Goal: work out whether renting a cloud GPU or buying my own card is cheaper for the way I really use AI, using my own numbers, and keep the result as a dated table.
Steps, in order:
1. Make a new empty folder called `rent-or-buy` in my home folder, and work only inside it. Tell me its full path.
2. Check Python 3 is installed, read-only (`python --version` or `python3 --version`). If it isn't, stop and tell me where to get it (https://www.python.org/downloads/). Don't install anything.
3. Ask me, one at a time, and accept a blank for any of them:
   a. the hours a week I'd really use a GPU;
   b. the card I'd buy, its price, and the page and date I read it on (a maker's or a major shop's own page);
   c. the hourly price to rent that same card, and the page and date I read it on (for example https://www.runpod.io/pricing, which I open in my browser myself);
   d. how many GB of models and files I'd keep on a rented machine;
   e. the card's power in watts (from the maker's spec page) and my electricity price per kWh from my bill.
   Don't fetch any web page for these: I type them in.
4. Write a small script `break_even.py` that uses only Python's standard library, takes those numbers and works out: break-even hours (card price ÷ hourly rent), weeks to break even at my hours a week, the same at 4 and 8 hours a day for comparison, a rented machine's stopped-disk cost a month (GB × the stopped-disk price I give, for example Runpod's $0.20 per GB a month for a stopped volume disk), and the card's power cost per hour of use (watts ÷ 1000 × price per kWh), leaving any sum blank if a number it needs is blank. Show me the script before running it, then run it.
5. If the `ollama` command exists on this computer, ask me first, then run `ollama ps` once (it only lists what's loaded) and tell me what the PROCESSOR column says for each model. "100% GPU" means it fits my card's memory; anything less means part of it spilled into system memory. If Ollama isn't installed, skip this step.
6. Write `rent-or-buy/result.md`: the date checked, a table of my numbers with the page and date I gave for each price, the results from step 4, the step 5 result if there is one, and these notes under it, word for word: "Example sums, not advice. Buying also needs a whole computer and power; renting also costs the hours a machine is left on and its stopped disk. Delete a rented machine with the trash icon when you're done (Terminate on Runpod, Destroy on Vast.ai)."
7. Copy `rent-or-buy-calculator.md` (it comes with this prompt, in the files linked from the video's description; if you can't find it, ask me for its path) into `rent-or-buy/`, and print its "Small jobs without a card" section to me.
Safety: work only inside `rent-or-buy`. Never ask for, read or store an API key, password or account login for any site. Don't sign up, rent, buy, start or connect to anything. If a step fails, stop, say what failed and leave nothing half-written outside the folder.
Output: the folder path, my break-even in hours and in weeks, and whether my model fits my card (if step 5 ran).
