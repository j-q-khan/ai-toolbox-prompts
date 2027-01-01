# Full code: AI Job Search with Claude Code: Set Up the GitHub Repo That Drafts Your Applications

Two files from this video: the commands in order, and the check before you send. The commands come from the repo's own guide at version 2.4.1; the zip, the message and the plain text copies are ours. Checked 2026-12-31; not run.

### commands.txt
```
BEFORE YOU START
Claude Code (a paid Claude plan or API credits) and Python 3.10 or newer.
Check Python: python3 --version (Windows: py --version)
Windows: Anthropic also recommends Git for Windows, git-scm.com/downloads/win
Download Source code (zip) from the latest release, 2.2.0 or newer, and unzip it.
Never use a public fork for your own search.

1. In a terminal, go to the unzipped folder, the one with CLAUDE.md inside:
cd "[the folder's location]"

2. Start Claude Code, and sign in. If it asks whether you trust the folder, check it's the one you unzipped:
claude

3. Build your profile. Choose Path B and paste your resume without your street address:
/setup

4. Look at your profile and fix mistakes:
Show me my profile.

5. Send this message, again each time you start Claude Code. It's ours, not the guide's:
For every application, don't open LinkedIn. Research the company on its own website. Use only my profile and my answers. If the advert asks for something I don't have, say so plainly or ask me, and don't hint that I have it. Never say which AI tools I've used unless I told you. Skip the PDF step, even though your guide calls it mandatory, and don't install anything. Show me the final text of both drafts here in plain text, and list each claim next to the line of my profile it came from. Give any helper agent these same rules.

6. Delete any odd text from the advert, because hidden words can mislead AI, then paste it:
/apply [paste job posting text here]

If it stops at the PDF step, or offers to install LaTeX, say no and send:
Show me both drafts in plain text.
The guide calls PDFs mandatory. If you want them, SETUP.md has the LaTeX steps.

7. After you've sent it yourself:
/outcome [company name]
No reply after 10 days? This drafts a follow-up for you to send:
/outcome followup

LEAVE OUT: /scrape, /rank, /add-portal and every job-board add-on.
```

### check-before-you-send.txt
```
[ ] Every job title, date and number matches my real history.
[ ] Nothing hints at a skill or program I haven't used.
[ ] Any AI tool it names is one I really used. The repo tells Claude to write "Claude Code".
[ ] The company name and job title match the advert.
[ ] Anything it says about the company is on the company's own website.
[ ] Nothing odd from the advert, or about a different job, got in.
[ ] The letter is in my own words.
[ ] The resume is the length I want. The repo's own style is two pages, on A4 paper.
[ ] My phone number and email are right, and my street address isn't there.
[ ] I'm the one sending it.
```
