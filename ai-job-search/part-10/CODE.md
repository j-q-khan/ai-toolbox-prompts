# Full code: AI Job Search: 10 Lesser-Known GitHub Repos to Find Jobs, Get Referred and Practice Interviews

One file from this video: a checklist of the ten repos, with the setup, what leaves your computer, the licence and the catch. Written from each repo's own page, checked 2027-01-01; nothing was installed.

### repo-checklist.md
```
# 10 lesser-known repos for a job search: what each does, the setup and the catch
# From each repo's own page, checked 2027-01-01. We haven't used these, and nothing was installed or run. Open the page again on the day.
# "Last change" is the newest commit on the main branch. Licence notes are general information, not legal advice.

## The ten, in the order of the video. Start with 1, then do one round with 10.
1. Job Seek  https://github.com/colophon-group/jobseek
   How you start it: a website, https://jseek.co
   Does: searches jobs from thousands of company career pages. You can follow companies and get one email a week.
   Steps: look up a company. To follow it, make an account, save a watchlist and turn on notifications.
   Setup: none. Searching needs no account.
   Leaves your computer: your searches, and your watchlists if you make an account.
   Catch: not every company is in there. You can ask for one on its GitHub page.
     Pro was US$10 a month after 7 days to try it, when checked. The search, the watchlists and the weekly email are free.
   Licence: MIT for the code; the job data is CC BY-NC 4.0. No release on GitHub. Last change: 2026-12-27.
2. freehire  https://github.com/strelov1/freehire
   How you start it: a website, https://freehire.me
   Does: gathers tech jobs and links each one to the original post.
   Setup: none to search.
   Catch: Pro was $9 a month when checked. It can fill in forms and apply for you. Leave that off, and send your own.
     Some jobs come from other job feeds and Telegram channels, so look at the original post before you apply.
   Licence: MIT. Latest release: 2027-01-01. Last change: 2027-01-01.
3. Remote Jobs for Devs  https://github.com/barrosohub/remote-jobs-for-devs
   How you start it: a website, https://remotejobsfor.dev
   Does: lists 35 job sites for software developers, and says who can apply by where they live, with the source.
   Setup: none, and no account.
   Catch: most sites are marked "Depends on the job", so check each post too. Some of the sites charge.
   Licence: MIT. No release on GitHub. Last change: 2026-12-31.
4. US Layoffs Tracker  https://github.com/kadoa-org/layoffs-tracker
   How you start it: a website, https://www.kadoa.com/layoffs
   Does: puts public layoff notices from 45 state labor departments in one place, by company, state and date.
   Setup: none.
   Catch: US only. It shows only layoffs that were big enough to need a notice, so an empty result doesn't prove there were none.
   Licence: its README says MIT, but there is no licence file. No release on GitHub. Last change: 2027-01-01.
5. warm-apply  https://github.com/goodnight000/warm-apply
   How you start it: typed commands, or a request to an AI coding assistant such as Claude Code, Codex or Cursor.
   Does: looks for people at a company who share your school or an old workplace, and drafts a note to them.
   Setup: Python 3.9 or later and a key from Monid, a paid data service. Mac or Linux; on Windows it needs WSL.
   Costs: about $1 on a typical day, its README says. Its default limits are $1.00 a run and $1.50 a day.
   Leaves your computer: searches go to Monid, and your AI company sees what the assistant reads, including your resume.
   Catch: it fills in application forms too, but stops before Submit. Leave form filling off, and its LinkedIn job search.
     The Monid links on its page are affiliate links.
   Free way first: search LinkedIn yourself for your old school or workplace plus the company's name.
   Licence: MIT. No release on GitHub. Last change: 2026-10-23.
6. YC Outreach  https://github.com/adityajha2005/yc-outreach
   How you start it: one typed command, python3 serve.py, then a page in your browser.
   Does: lists startups backed by Y Combinator, with the founders' names. Tick "hiring" to hide the ones with no open jobs.
   Setup: Python 3.9 or later. No key and no account.
   Catch: most email addresses are guesses. In its own check of 151 addresses, the first guess was right about 80% of the time.
     If the company's website lists an address, use that. Write to one person at a time.
   Licence: MIT. No release on GitHub. Last change: 2026-10-21.
7. Cold Message Writer  https://github.com/felixleezd/cold-message-writer
   How you start it: add it to Claude as a skill, a set of instructions.
   Does: helps you write a short message about the other person, with one small thing to ask.
   Setup: on claude.ai, download its zip and upload it under Skills. That needs a paid plan. It works in Claude Code too.
   Leaves your computer: what you type goes to Anthropic, the maker of Claude.
   Catch: bring one true thing about the person. Check every line before you send it.
   Licence: MIT. No release on GitHub. Last change: 2026-12-16.
8. JobShft  https://github.com/ericakfranz/jobshft
   How you start it: a download, plus your own ChatGPT or Claude account. A free plan is enough to start.
   Does: short daily exercises where you talk out loud about things you've done at work.
   Setup: about 20 minutes, once. Open START-HERE.md first. Nothing to install.
   Leaves your computer: what you tell the AI assistant goes to its maker. JobShft itself has no server.
   Licence: MIT. Latest release: v1.0.0, 2026-12-02. Last change: 2026-12-02.
9. MockRoom  https://github.com/krishbuilds01/MockRoom
   How you start it: a website, https://beta-mockroom.vercel.app
   Does: a voice interview with 5 questions, then a score. Mostly for students and new graduates going into tech.
   Setup: sign in with a GitHub account. The voice needs Chrome or Edge.
   Leaves your computer: your sessions are saved to your account.
   Catch: the score is the tool's opinion. For practice only, never during a real interview.
   Licence: MIT. No release on GitHub. Last change: 2026-12-10.
10. Open Career Skills  https://github.com/squerne/open-career-skills
   How you start it: copy one prompt and paste it into ChatGPT, Claude or Gemini.
     https://github.com/squerne/open-career-skills/blob/main/prompts/mock-interviewer.md
   Does: a practice interviewer who stops you when you ramble and asks what you did yourself.
   Steps: copy everything below the line on that page and paste it as your first message. Tell it the job and the stage, answer one question at a time, and say "end interview" for the feedback.
   Setup: none for the prompt. The other skills in the repo need Claude Code or the Claude app.
   Leaves your computer: your answers go to the maker of the chat app you use.
   Catch: the feedback is an AI's opinion. Use the rewritten answer only if every word is true.
   Licence: MIT. No release on GitHub. Last change: 2026-12-30.

## Before you use any of them
[ ] I took my street and house number off my resume.
[ ] I know which AI company receives it, and I chose its training setting. Claude: your name, Settings, Privacy, Help Improve our AI models.
[ ] I never put my details in a public fork or a public repo.
[ ] Nothing signs in to LinkedIn or fills in a form for me.
[ ] Every message is true, and I send each one myself.
```
