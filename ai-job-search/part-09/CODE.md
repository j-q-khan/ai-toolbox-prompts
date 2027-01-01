# Full code: 10 Open-Source Repos for AI Job Search

One file from this video: a checklist of the ten repos, with the setup, what leaves your computer, the licence and the catch. Written from each repo's own page, checked 2026-12-31; nothing was installed.

### repo-checklist.md
```
# 10 open-source repos for a job search: what each does, the setup and the catch
# From each repo's own page, checked 2026-12-31. Nothing was installed or run. Open the page again on the day.
# "Last change" is the newest commit on the main branch. Licence notes are general information, not legal advice.

## The ten, in the order of the video. Start with 1, or 2 if you need a new resume.
1. Reactive Resume  https://github.com/reactive-resume/reactive-resume
   How you start it: a web page.
   Does: shows the text hiring software pulls out of your PDF. Also builds resumes and letters, and tracks applications.
   Use it for: a check before you send a resume. Open https://rxresu.me/ats-checker
   Steps: paste the job posting (optional), then Choose a PDF. The report shows the text it found.
   Setup: none for the checker. The builder needs a free account.
   Leaves your computer: nothing from the checker ("The file is never uploaded"). The builder stores your resume on its server.
   Catch: the score is about how well the text comes out, "not your chances of getting the job".
     If you host it yourself, use 5.0.19 or later: older versions had a critical security problem.
   Licence: MIT. Latest release: v6.1.4, 2026-12-27. Last change: 2026-12-28.
2. Lanjut  https://github.com/rimzzlabs/lanjut
   How you start it: a web page.
   Does: builds a resume and letter in your browser, with a small job tracker. Open https://lanjut.org
   Use it for: a resume with no account.
   Leaves your computer: not your resume, unless you connect an AI assistant in the desktop app.
   Catch: clear your browser's data and it's gone. Download a backup from the profile menu.
   Licence: AGPL-3.0. Latest release: v1.8.2, 2026-11-23. Last change: 2026-12-31.
     AGPL-3.0: using it is fine. If you change it and offer it to others online, you have to share your changes.
3. ATS Buddy  https://github.com/seehiong/ats-buddy
   How you start it: a web page, on a strong computer.
   Does: compares your resume with one advert. A score, missing keywords and suggestions.
   Use it for: AI feedback without uploading a resume. Open https://seehiong.github.io/ats-buddy/
   Setup: Chrome or Edge on a desktop with a good graphics chip. It downloads a model first, 1.6 to 6.3 GB.
   Leaves your computer: "Nothing crosses the network", its README says.
   Catch: your computer may slow down, and small models make mistakes. Check its rewritten resume line by line.
   Licence: MIT. No release on GitHub. Last change: 2026-08-10.
4. Resume Matcher  https://github.com/srbhr/Resume-Matcher
   How you start it: typed commands.
   Does: keeps a master resume and suggests changes for each advert, for you to check.
   Setup: Python and Node.js, or Docker, plus an AI key or a model on your own computer.
   Leaves your computer: your resume and the advert go to the AI company you choose, unless the model is on your computer.
   Catch: its rule against adding skills is an instruction to an AI, so check every line.
     Skip its "Claude subscription" option: its README says that option may break Anthropic's rules.
   Licence: Apache-2.0. Latest release: v1.4.0, 2026-10-21. Last change: 2026-12-30.
5. Dossier  https://github.com/AienTech/dossier
   How you start it: an installer.
   Does: keeps one profile, drafts a resume and letter per job, and tracks each one from draft to offer.
   Use it for: several applications at once.
   Setup: an app for Windows or Linux (a Mac needs Docker), plus an AI model: a key, or one on your own computer.
   Leaves your computer: with a hosted AI, the advert and your profile without contact details. Importing a resume sends all of it.
   Catch: the Windows app isn't signed, so Windows may warn you. If that worries you, choose another tool.
     Leave the JSearch job source off: it covers LinkedIn and Indeed.
     If you connect Gmail, it can send an application after you confirm. Send from your own email instead.
   Licence: AGPL-3.0. Latest release: v1.17.0, 2026-12-29. Last change: 2026-12-29.
     AGPL-3.0: using it is fine. If you change it and offer it to others online, you have to share your changes.
6. JobSync  https://github.com/Gsync/jobsync
   How you start it: typed commands.
   Does: logs each application, its stage and its interviews, on your own computer.
   Setup: Docker. AI is optional.
   Leaves your computer: nothing, unless you add an online AI company.
   Catch: set your own ENCRYPTION_KEY in the .env file before you save any AI key. Finish the admin account before
     anyone else can reach it. Never put real details in the public demo.
   Licence: MIT. Latest release: v1.3.0, 2026-12-20. Last change: 2026-12-21.
7. Interview Coach  https://github.com/J3rry320/interview-coach
   How you start it: typed commands.
   Does: a mock interview for the job you name, with scores and the points you missed.
   Setup: Node.js 20 or later, and an AI key or a model on your own computer.
     npx interview-coach configure
     npx interview-coach start
   Leaves your computer: your answers go to the AI company you choose. If you speak, your browser may send the audio to a speech service.
   Catch: the score is the tool's opinion. For practice only, never during a real interview.
   Licence: MIT. Latest release: v2.0.0, 2026-07-14. Last change: 2026-07-18.
8. career-ops  https://github.com/career-ops-hq/career-ops
   How you start it: typed commands, for people who already use an AI coding tool.
   Does: scores one job against your resume, tells you to skip a weak fit, and drafts a resume and answers.
   Setup: Node.js and an AI coding tool.
     npx @santifer/career-ops init
   Leaves your computer: your resume goes to the AI company you choose. Its shared job map gets your search filters only if you say yes.
   Catch: use 1.38.0 or later. Before that, the form filler in its optional web app could submit an application form. Don't use the form filler:
     paste the advert, and send the application yourself. Older versions had two more security problems, also fixed.
   Licence: MIT. Latest release: v2.0.0, 2026-12-16. Last change: 2026-12-31.
9. Resume Template (LaTeX Resume Builder)  https://github.com/devcelio/resume-template
   How you start it: typed commands, for people who already use an AI coding tool.
   Does: turns an old resume into one page, then shows what matches an advert and what's missing.
   Setup: in Claude Code, type these two lines. PDFs also need a free tool called Tectonic, and it asks before installing one.
     /plugin marketplace add devcelio/resume-template
     /plugin install latex-resume@resume-template
   Leaves your computer: your resume and the advert go to your AI tool's maker.
   Catch: "use only facts the user gave you" is an instruction to an AI, not a lock. Check every line.
   Licence: Apache-2.0. No release on GitHub, so write down the date you installed it. Last change: 2026-12-08.
10. RenderCV  https://github.com/rendercv/rendercv
   How you start it: typed commands and a text file.
   Does: turns a text file into a neat PDF resume. No AI needed.
   Use it for: one file per job, so you can see what changed.
   Setup: Python 3.12 or later.
     pip install "rendercv[full]"
     rendercv new "Your Name"
     rendercv render "Your_Name_CV.yaml"
   Catch: no editor, only a text file. rendercv.com is a separate hosted service, and we didn't check its price.
   Licence: MIT. Latest release: v2.8, 2026-03-21. Last change: 2026-12-14.

## Before you use any of them
[ ] I took my street address off my resume.
[ ] I know which AI company receives it, and I chose its training setting. Claude: your name, Settings, Privacy, Help Improve our AI models.
[ ] I never put my details in a public fork or a public repo.
[ ] Nothing it does searches LinkedIn or Indeed, or fills in a form for me.
[ ] Every line it wrote about me is true. A missing skill stays missing.
[ ] I send every application myself.
```
