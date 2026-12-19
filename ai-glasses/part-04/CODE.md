# Full code: Build Your First AI Glasses App With Claude



### first-glasses-app-starter-steps.md
```
# Your first AI glasses app with Claude: starter steps (checked 2026-12-18)

- Every step is from Even Realities' own developer docs and repos, read on 2026-12-18. Commands and versions change: if a line here doesn't match the page, the page wins.
- We don't own any glasses. Nothing here was worn, cloned, installed, run or tested by us. Any output shown is "Example output" from the template's code.
- Mid level: you've used a terminal. New to Claude Code? Our install video: https://youtu.be/5yBX_yAKP7o

## What you need
- Claude Code (Anthropic's coding assistant for your terminal).
- Node.js. Even's quickstart (2026-11-28): "Use Node 22.13+ (22.x) or Node 24+ for the CLI and current Vite starter." (The plugin README says v18 or later; the docs' figure is newer.)
- No glasses for steps 1 to 3. Even: "You can build a lot in the simulator alone."

## 1. Add Even's plugin to Claude Code (everything-evenhub, MIT, Even Realities)
In Claude Code, type:
    /plugin marketplace add even-realities/everything-evenhub
    /plugin install everything-evenhub@everything-evenhub
(Even's Claude Code page gives the second line as /plugin install everything-evenhub.)
Repo: https://github.com/even-realities/everything-evenhub
Docs: https://hub.evenrealities.com/docs/learn/claude-code

## 2. Ask Claude for the minimal starter (evenhub-templates, MIT, Even Realities)
In Claude Code, type:
    /template --minimal hello-glasses
Even's docs: the skill "Pulls minimal ... renames package.json / app.json; runs npm install".
Or Even's first prompt: Build me a hello-world app for the Even G2 glasses that shows "Hello, Even!" on the display.
Without Claude (the template README):
    npx degit even-realities/evenhub-templates/minimal my-app
    cd my-app
    npm install
Note: on 2026-12-18 the template pins SDK ^0.0.10 and simulator ^0.7.2; Even's docs list SDK 0.0.16 and simulator 0.9.5 as current.

## 3. Run it in the simulator
In the app folder (minimal/README.md):
    npm run dev
then, in a second terminal:
    npm run simulate
Example output (the template's own text, not run by us):
    Hello from G2!
    Tap to count · double-tap to exit.
After a click:
    Taps: 1
    Tap to count · double-tap to exit.
- Even: the simulator "is not a hardware emulator. Performance, frame pacing, BLE timing, and real-device quirks are not reproduced."
- The easiest thing to get wrong (template README): "A single tap therefore arrives as an envelope with no eventType field at all". Keep the template's eventTypeOf function when you or Claude add features.

## 4. On your own Even G2 (Developer Mode)
- Your Even Realities account is made in the Even Realities phone app; "the web hub does not have a sign-up flow".
- Even: "There is no toggle. Signing in to the web hub flips your account to developer; the next restart of the phone app surfaces the developer section."
- Then: npx evenhub qr --url http://YOUR-LAN-IP:5173 and tap Scan QR in the Even Hub tab of the phone app.
- Docs: https://hub.evenrealities.com/docs/get-started/quickstart/hardware

## 5. Who can install it today (Even's words)
| Stage | Who gets it | Page |
|---|---|---|
| Local testing (QR) | you, with Developer Mode | https://hub.evenrealities.com/docs/test/local-testing |
| Private build | "Private builds are tied to your account." | https://hub.evenrealities.com/docs/test/private-testing |
| Beta | testers you add in the dev portal | https://hub.evenrealities.com/docs/test/beta-testing |
| Public build | "Everyone, from the store, once the version is published." after review | https://hub.evenrealities.com/docs/ship/app-submission |
- "Can I publish a hotfix without going through review? No." (Even FAQ)
- Even Hub's developers are in a pilot: "You don't have to join Discord to be in the pilot" (https://hub.evenrealities.com/).

## 6. Privacy
- The G2 has no camera ("Camera-free. By design."). Even's docs: plugins "can still reach the phone camera and album through the SDK when the user grants permission."
- Microphone access is a declared permission: {"name": "g2-microphone", "desc": "..."}
- Review checks: "Privacy policy covers every permission the app requests." and "Every requested permission must actually be used in app code."

## The other route: Meta Ray-Ban Display web apps
- meta/meta-wearables-webapp (BSD licence, Meta's own repo): "An AI toolkit that helps you build Web Apps for Meta Ray-Ban Display glasses. It contains plugins for Muse Code, Claude Code, Codex, and Cursor." https://github.com/meta/meta-wearables-webapp
- Claude Code (README):
    /plugin marketplace add https://github.com/meta/meta-wearables-webapp
    /plugin install meta-wearables-webapp@meta-wearables
- It needs "a publicly available HTTPS URL" before it reaches glasses; Meta's FAQ: "People with Developer Mode can add it by URL, deeplink, or QR code." Approved apps work "without Developer Mode" after review. https://developers.meta.com/wearables/faq/
- Meta's phone toolkit repos (meta-wearables-dat-ios, -android) are under the Meta Wearables Developer Terms: free to use under those terms, not open source.
```
