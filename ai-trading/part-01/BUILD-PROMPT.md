# Claude build prompt: AI Trading: Does It Actually Work? What AI Trading Tools Really Do

Part 1 of the AI Trading series. Education only, not financial advice. Paper trading only. Copy everything below the line into Claude.

What it builds: the "Questions to ask before you trust an AI trading tool" checklist (ai-trading-tool-checklist.md, in this folder), filled in for one tool you name, from that tool's own pages and the regulators' look-up pages, with a source link for every answer.
What you need: Claude (Anthropic's assistant) with web search turned on, and the name and website of one tool you're looking at.
Safety: it signs up for nothing, logs in nowhere, enters no details, names no stock and recommends nothing; it repeats no return, win rate or profit claim.
Use this in Claude (Anthropic's assistant) with web search turned on, before you sign up for any trading tool. Paste the prompt, then the checklist from the description (BUILD-PROMPT.md in the files folder carries both, so you paste one thing). It fills in the checklist for one tool, from that tool's own pages and the regulators' look-up pages, and marks anything it couldn't check. Written 2026-12-06. Education only, not financial advice. Nothing here was run for the video.

---

Goal: fill in the "Questions to ask before you trust an AI trading tool" checklist for one tool I name, so I can decide whether to try it on paper.
Steps, in order:
1. Ask me for the tool's name and its website. Don't guess.
2. From the tool's own website, terms and help pages only, answer each question in the checklist that comes after this prompt (ai-trading-tool-checklist.md, linked in the description), quoting the tool's own words with a link for each answer. Where a page doesn't say, write "not stated" rather than guessing.
3. Check FINRA BrokerCheck (brokercheck.finra.org) and the SEC's adviser search (adviserinfo.sec.gov) for the company's name, and tell me what you found, or that you found nothing, with the links. If you can't search those pages yourself, say so and give me the links to check by hand; finding nothing doesn't prove a company isn't registered. Don't conclude more than the pages say.
4. Flag in red anything that matches the regulators' red flags: promised or guaranteed returns, win rates or profit screenshots used as proof, pressure to act fast, payment only in crypto, or a request for my broker password.
5. Don't repeat any return, win rate, back-test figure or profit claim the tool makes; write "makes performance claims" instead.
Safety: education only. Don't recommend buying, selling or holding anything, and don't name any stock. Don't sign up, log in, or enter any details anywhere. If a page asks for an account, stop and tell me.
Output: the filled-in checklist as a table (question, answer, source link), then a short list of the red flags you found, then the questions you couldn't answer.

The checklist it fills in:

# Questions to ask before you trust an AI trading tool (checked 2026-12-06)

Education only, not financial advice. This checklist doesn't tell you whether a tool is good; it helps you find out what it really does before you risk anything. Try every tool with paper trading (pretend money) first.

To keep a copy: paste it into Notepad and save it with the box called Save as type set to All files. On a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## 1. What is it?
- [ ] Which kind is it: a screener (filters the market), a chart-pattern tool (flags shapes on a chart), an assistant (answers questions), or a bot (places trades by itself)?
- [ ] Who makes it, and where is the company based? Is there a real address and a way to reach a person?
- [ ] Does it say, in its own words, that it can make mistakes, or that it isn't financial advice? (TradingView's Copilot page says it is "an assistant, not an advisor".)

## 2. Who is behind it?
- [ ] If it handles your money or gives investment advice, is the firm registered? Look it up on FINRA BrokerCheck (brokercheck.finra.org) and the SEC's adviser search (adviserinfo.sec.gov).
- [ ] Is it a company you found yourself, or someone who contacted you first? FINRA lists "high-pressure sales tactics by unregistered individuals" as a red flag.

## 3. What does it claim?
- [ ] Does it promise returns, a win rate, or "can't lose"? The CFTC: "claims of high or guaranteed returns are red flags of fraud".
- [ ] Does it show profit screenshots or back-test results as proof? A backtest shows what rules would have done on past prices, not what happens next. Screenshots show the people who won, not the ones who didn't.
- [ ] Does it say how it uses AI, in plain words? The SEC has charged firms over false and misleading statements about their use of AI.

## 4. What can it do with your money?
- [ ] Can it place trades on its own? If so, can you turn that off, set limits, and see every trade?
- [ ] Does it ask for your broker password? (Never give it. A real tool connects with a key you can switch off.)
- [ ] Does it ask you to pay in crypto, or to send money to it rather than to a registered broker?
- [ ] What does it cost, every month, with the date you checked? Write the price down from its own pricing page.

## 5. Before you try it
- [ ] Is there a paper-trading or practice mode? Use that first, for a few weeks.
- [ ] Do you have a written plan: why you'd enter, when you'd get out, how much of your practice money goes in, and what would prove you wrong?
- [ ] Could you explain what the tool did on each trade? If not, keep it on paper.

The regulators' own words:
- CFTC, Jan 25, 2024: "AI technology can't predict the future or sudden market changes." https://www.cftc.gov/PressRoom/PressReleases/8854-24
- FINRA, Jan 25, 2024: "Even when based on accurate input, information resulting from AI can be faulty, or even completely made up." "Investment claims that sound too good to be true usually are." https://www.finra.org/investors/insights/artificial-intelligence-and-investment-fraud
- SEC, Mar 18, 2024: two investment advisers charged with false and misleading statements about their use of AI. https://www.sec.gov/newsroom/press-releases/2024-36
