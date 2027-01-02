```text
1. FIND REPEAT BUYERS (with usaspending-mcp-server connected)
Search U.S. contract awards for the keyword [after hours answering],
from January 1, 2022 to today.
Open each award to get its awarding office and the number of offers received.
List the offices that bought it more than once.
For each purchase give the award ID, date, amount, full description,
the number of offers received and a link to its USAspending page.
Leave out anything that only matches by accident, and tell me what you left out.
If you didn't check every result, say how many you checked.

2. PROOF OR NOISE? (paste what you found)
Here is what I found: [paste purchases, ads or reviews, no reviewers' names].
Make a one-page evidence log: what I found, who paid, when,
did the same buyer come back, proof or noise, and why.
Proof means the same buyer bought the same thing again.
One purchase, an ad, a launch or a list of sellers is a clue.
A match that isn't about my idea is noise.
Count complaints by cause: price, refunds or cancelling, support, setup, the AI itself.
Never guess, and write NONE YET where I have no proof.

CONNECT THE REPO (from the project's own guide)
Claude's desktop app: download usaspending-mcp-server.mcpb from
https://github.com/cyanheads/usaspending-mcp-server/releases/latest
and open it in the app. No key, no account.
Claude Code (needs Node.js 24 or later):
claude mcp add usaspending-mcp-server -- npx -y @cyanheads/usaspending-mcp-server
The first command in its guide uses the maker's own server instead,
so your searches would pass through it.
```
