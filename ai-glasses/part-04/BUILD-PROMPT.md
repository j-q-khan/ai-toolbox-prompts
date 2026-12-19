# Build prompt: your first AI glasses app with Claude (checked 2026-12-18)

Use this in Claude Code. It reads Even Realities' public docs and repos, then sets up Even's minimal starter app and runs it in Even's simulator, asking before every install. It signs in to nothing and touches no glasses.

Goal: set up my first Even Realities G2 glasses app from Even's own minimal template and run it in Even's simulator on this computer, following only Even's own docs and READMEs as they are today, and asking me before installing anything.
Steps, in order:
1. Fetch and read these pages, and use what they say today, not what you remember: https://hub.evenrealities.com/docs/learn/claude-code , https://hub.evenrealities.com/docs/get-started/quickstart/install-tools , https://hub.evenrealities.com/docs/get-started/quickstart/first-app , https://hub.evenrealities.com/docs/test/simulator , https://github.com/even-realities/evenhub-templates (README and minimal/README.md) and https://github.com/even-realities/everything-evenhub (README). If a page won't load, say so and don't guess.
2. Check what I have: run node --version and npm --version and tell me whether they meet the Node version Even's quickstart asks for (on 2026-12-18 it said "Use Node 22.13+ (22.x) or Node 24+"; follow it, not the READMEs' older v18 line). If not, stop and tell me where Even's docs say to get Node; don't install it yourself.
3. Ask me which folder to work in and what to call the app. Wait for my answer.
4. Tell me, quoting the README, the two commands that add Even's everything-evenhub plugin to Claude Code, and let me run them myself. Wait until I say they're done.
5. Before each install step, show me the exact command and wait for my yes: the template copy (the plugin's template skill, or npx degit even-realities/evenhub-templates/minimal), npm install inside the new folder, and installing Even's simulator if the template's own copy isn't enough. Tell me the template pins older SDK and simulator versions than the docs list as current, and ask whether to keep them.
6. Start the app with npm run dev, then open the simulator with npm run simulate, and tell me what the docs say I should see. Don't change any code yet.
7. Write first-glasses-app.md in the app folder: the date you read the pages, every command you ran, what Even's simulator page says it can't show, and Even's own steps for Developer Mode, private builds, beta testers and review, quoted. Ask before writing if the file exists.
Safety: work only inside the folder I name; install nothing without my yes; don't sign in to anything, don't run evenhub login, qr, pack or upload, don't add API keys, and stop the dev server and simulator when I say I'm done.
Output: first-glasses-app.md, the app running in the simulator, and a two-line summary of what to try next.
