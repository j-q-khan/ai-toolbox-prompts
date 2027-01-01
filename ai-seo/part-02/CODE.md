# Full code: AI SEO Keyword Research with Claude: Find What People Search For

Two files from this video: the filter to paste into Search Console, and the prompts.

### customer-words-filter.txt
```
\b(plane|flight|leak|leaks|leaking|leaked)\b
```

### prompts.md
```
1. CUSTOMER QUESTIONS INTO SEARCHES
In your email, search for these one at a time, with the quote marks:  "how much"   "how long"   "can you"
Copy about ten questions. Take out names, addresses, order numbers and anything private. Then paste:

Here are questions from my customers, with private details removed.
For each one, give me the short Google search behind it, in the customer's own words, not trade words.
Don't give me search numbers.
Questions: [paste them]

2. CHECK THE WORDING IN GOOGLE (no prompt needed)
Use a private window, so your own past searches don't change what you see.
a) Type the phrase and stop. Look at the suggestions. Don't press Enter.
b) Click in front of the first word and press space. Look again: it can suggest words that go in front.
c) Click between two words and press space. Look again.
Suggestions change by place, language and day. They don't show how many people search.

3. SORT THE LIST INTO PAGES
Group these phrases by what the person wants.
Give me one page for each group, and tell me which ones fit a page I already have.
Don't make two pages that answer the same thing, and don't give me search numbers.
My page titles: [paste them]
Phrases: [paste them]

4. THE SEARCH CONSOLE FILTER
Performance, + Add filter, Queries, Custom (regex), paste, Apply.
Use the line in customer-words-filter.txt. Swap its words for the ones your own customers use.
Put an upright line between words, with no spaces around it.
Each word must match exactly: "leak" won't find "leaking". Add every form you need.
The \b at each end means whole words only, so "plane" doesn't bring up "planet".
Nothing shows? Your site may be new, or nobody has searched with those words yet. Take the filter off and look at the whole list.

5. YOUR SENT REPLY INTO A PARAGRAPH
Find a reply you've already sent about that question. Take out private details. Then paste:

Turn this reply into one paragraph for my page, for someone searching [the phrase].
Use only the facts in my reply. Don't add any.
My reply: [paste it]
Check every word before it goes on your site.

6. A BIGGER PILE OF MESSAGES: THE CUSTOMER-RESEARCH SKILL
From marketingskills by Corey Haines (open source, MIT): https://github.com/coreyhaines31/marketingskills/releases/latest
a) Under Assets, download customer-research-claude-web.zip. Don't unzip it, and don't take "Source code (zip)".
b) In Claude: Plugins, Add, Upload plugin. Older menu: Customize, Skills, +, Create skill, Upload a skill. Code execution must be switched on.
c) Take out private details, then paste:

Use the customer-research skill. Make a quote bank from these messages: my customers' exact words, sorted by theme. Don't reword them.
Messages: [paste them]

It may ask what your goal is first. It finds wording, not how many people search, so check each phrase in Google.
```
