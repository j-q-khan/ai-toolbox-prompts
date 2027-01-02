# Full code: AI Agent Ideas: How to Find Ones Businesses Already Pay For

Two files from this video: the evidence log and the prompts.

### evidence-log.md
```
EVIDENCE LOG: DOES ANYONE ALREADY PAY FOR THIS?
Sources checked January 1, 2027. Nothing here promises income.
An amount is one dated purchase, never what an agent costs.

My idea: ________________________   Whose chore is it: ________________________

[ ] 1. Search the AI word: https://www.usaspending.gov/search
       Filter by Keyword: chatbot, press Add.
       Award Description: renewal, press Add. Then Submit.
       Don't put both words in the keyword box. Typed together they found
       nothing, and added one by one they match either word.
[ ] 2. Search the chore: what do people buy today to get this done?
       Press Reset filters. Then Filter by Keyword only, such as:
       after hours answering
       Look for the same first six characters of the Prime Award ID in
       different years. They're the buying office's code.
[ ] 3. Open each match and go to Additional Information. Write down the
       Awarding Office (Agency Details) and the Number of Offers Received
       (Competition Details).
[ ] 4. Count one- and two-star reviews of a similar product by cause. No names.
[ ] 5. Fill in the log. Write NONE YET where there's no proof.

PROOF = the same buyer bought it again.
CLUE  = one purchase, an ad still running, a launch, a list of sellers.
NOISE = it matched my words, but it isn't about my idea.

| What I found | Who paid | When | Amount | Offers | Came back? | Proof, clue or noise |
|--------------|----------|------|--------|--------|------------|----------------------|
|              |          |      |        |        |            |                      |
|              |          |      |        |        |            |                      |
|              |          |      |        |        |            |                      |
|              |          |      |        |        |            |                      |

COMPLAINTS   price ___  refunds or cancelling ___  support ___  setup ___  the AI ___
             Reviews counted: ____   One thing I could do better: ____________________

The biggest gap: ____________________   Who I'll ask about it: ____________________
Early sign it's weak: I can name ten sellers and nobody who bought twice.
Check again on the 1st of each month: same words, newest first.

MADE-UP EXAMPLE (Nora, a tax office; the purchases are real)
US Embassy Canberra, after-hours answering | 2022, 2023, 2024, 2026 | came back | PROOF
  that the job gets paid for. It isn't typed chat, and it isn't a tax office.
A tax office paying for after-hours booking | NONE YET | ask one
```

### prompts.md
```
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
