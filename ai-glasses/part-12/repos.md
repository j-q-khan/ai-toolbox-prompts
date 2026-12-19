# Five open-source repos for AI glasses (Part 2 of 2)

AI Glasses series, Part 12. Each repo was checked on 2026-12-18 from its GitHub page, LICENSE file and README, read as text through the GitHub API: who makes it, the licence, whether it's archived, the last commit, what it needs and what its install step runs. **Nothing here was installed, cloned or run, and we don't own any glasses.** Every quote is the repo's own words. Repos change: if a line here doesn't match the repo, the repo wins.

About the licences: Apache-2.0, MIT and BSD-3-Clause all let you use, change and share the code if you keep the copyright and licence notice. Apache-2.0 also asks you to mark files you changed and includes a patent grant. CC BY 4.0 (Smart Glasses Skills' data) asks you to credit the source.

| Repo | Maker | Licence | Last commit | Needs | Checked |
|---|---|---|---|---|---|
| Mentra-Community/LiveCaptionsOnSmartGlasses | Mentra | Apache-2.0 | 2026-09-03 | Bun, a MentraOS account; glasses running MentraOS to see it on glasses | 2026-12-18 |
| even-realities/everything-evenhub | Even Realities (official) | MIT | 2026-12-09 | Node.js v18 or later, Claude Code or Codex CLI; Even Realities G2 to install on glasses | 2026-12-18 |
| meta/meta-wearables-webapp | Meta (official) | BSD-3-Clause | 2026-12-16 | Claude Code, Codex, Cursor or Muse Code; Node; public HTTPS hosting; Meta Ray-Ban Display to use on glasses | 2026-12-18 |
| brilliantlabsAR/noa-app | Brilliant Labs (official) | Apache-2.0 | 2026-12-15 | Flutter (via fvm), Xcode or Android Studio, your own server and Firebase, TheStage AI SDK access; Halo glasses optional | 2026-12-18 |
| hinty-eu/smart-glasses-skills | the team behind Hinty Voice Assistant | Apache-2.0 (code, skills), CC BY 4.0 (data) | 2026-11-15 | Any coding agent that loads Agent Skills; no glasses needed for the skills | 2026-12-18 |

## 1. Mentra's Captions app
https://github.com/Mentra-Community/LiveCaptionsOnSmartGlasses
- What it is: "A real-time live captions app for MentraOS smart glasses. Displays transcriptions from the glasses microphone directly in the user's field of view."
- MentraOS (https://github.com/Mentra-Community/MentraOS, Apache-2.0) is Mentra's own system: "MentraOS is how developers and businesses build smart glasses apps." Its README says "Officially supported: Mentra Live and Even Realities G2."
- Use cases: see transcriptions of what people say, as they talk, on glasses that run MentraOS; and learn how a MentraOS app gets speech as text and puts it on the display. The README's own lines: `session.subscribe("transcription");` and `session.layouts.updateText({ text: data.text });`.
- Install step, as the README gives it: `bun install`, then copy `.env.example` to `.env` and add your settings, then `bun run dev`. It starts two local servers (ports 3333 and 3334) and signs you in through MentraOS in the browser.
- Note: the README's setup says `MENTRAOS_API_KEY` is "Required", while its variables table says it's optional (needed for glasses, not for the web view). Use a throwaway key.
- What it doesn't say: nothing about who it's for beyond "MentraOS smart glasses"; no languages are listed.

## 2. Everything EvenHub (Even Realities)
https://github.com/even-realities/everything-evenhub
- What it is: "an AI coding agent skill set for Even Realities G2 smart glasses app development." "Works with Claude Code and Codex CLI."
- A skill is a folder of instructions a coding agent loads when a task needs it.
- Use cases (the README's own examples): `/widgets "add a delivery status Dashboard card"` and `/notifications "notify when a parcel is ready for collection"`. Even says: "The Simulator previews the Plugin experience only; Widgets use phone preview, and notifications require an installed build."
- Install step, in Claude Code: `/plugin marketplace add even-realities/everything-evenhub` then `/plugin install everything-evenhub@everything-evenhub`. This adds a plugin to Claude Code.
- Even G2: display glasses with no camera ("Camera-free. By design.", evenrealities.com). Apps reach the glasses through Even Hub, Even's app store, where submissions are reviewed.

## 3. Meta Wearables Web App AI Toolkit (Meta)
https://github.com/meta/meta-wearables-webapp
- What it is: "An AI toolkit that helps you build Web Apps for Meta Ray-Ban Display glasses. It contains plugins for Muse Code, Claude Code, Codex, and Cursor."
- A web app here is "standard HTML/CSS/JavaScript applications rendered on Meta Ray-Ban Display (MRBD) glasses".
- Use cases: describe an app and let the agent build and test it (the README's example is a five-day weather forecast); and add voice control with the `ai-glasses-webapp-webmcp` skill: "WebMCP lets your app register tools that Meta AI can call, so the wearer can operate it by speaking to the assistant" ("Hey Meta, add all the ingredients for lasagna to my cart.").
- Install step, in Claude Code: `/plugin marketplace add https://github.com/meta/meta-wearables-webapp` then `/plugin install meta-wearables-webapp@meta-wearables`. The README also offers a remote install script piped to bash; we don't recommend that route (use the plugin commands, which you can see).
- To use it on glasses: "Your web app must be hosted at a publicly available HTTPS URL", then you add it in the Meta AI app (Devices, Display Glasses settings, App connections, Web apps, Add a web app). Camera and microphone capture on the glasses "needs glasses software v131 or later and verified Developer Mode".
- No glasses? "The Meta Ray-Ban Display Simulator is a Chrome extension that recreates the 600×600 display surface of Meta Ray-Ban Display glasses in your browser."
- Licence: BSD-3-Clause, read from the LICENSE file ("Copyright (c) Meta Platforms, Inc. and affiliates."). Meta's separate glasses SDKs (meta-wearables-dat-ios and -android) are under Meta's developer terms, not an open-source licence.

## 4. Noa (Brilliant Labs)
https://github.com/brilliantlabsAR/noa-app
- What it is: "Noa is the Flutter companion app for the Brilliant Labs Halo glasses." The code is "published so you can … learn from it and build your own apps on it. It is not a kit for rebuilding Noa as it ships".
- Use cases: see how a phone app talks to glasses ("Halo connects over Bluetooth LE": display cards, audio, firmware updates); reuse the voice pipeline, map or mini-apps code in your own app.
- Limits, in its words: "The Noa server is not included." On-device AI comes from TheStage AI's SDK, which needs access and a key. "Firebase is yours to add." "So the app does not run as-is from a fresh clone."
- Privacy, in its words: "The app sends data only to the server you configure, plus the services you set up." "What your server stores, and for how long, is up to your server."
- Install step: `./scripts/setup_dev.sh` (pins Flutter with fvm, creates `.env`, links the SDK, runs `pub get`), then `fvm flutter run`. The first build downloads native parts from github.com. Treat it as code to study.
- Licence note: the app's code is Apache-2.0; "The Noa, Halo and Brilliant Labs names and logos are not covered by it".

## 5. Smart Glasses Skills (Hinty)
https://github.com/hinty-eu/smart-glasses-skills
- What it is: "Agent skills that teach coding agents to build apps for smart glasses from every major brand."
- Use cases: ask your agent which glasses to build for ("Which glasses to build for and what can ship this month", "with a source and a date for every fact"); and start from its captions example, "one server and four targets (web, Even Hub, Android, iOS)".
- Limits, in its words: "Nothing has been tested on real glasses yet". Vendor facts were checked on 2026-11-08 and 2026-11-09.
- Install step: `npx skills add hinty-eu/smart-glasses-skills`, or in Claude Code `/plugin marketplace add hinty-eu/smart-glasses-skills` then `/plugin install smart-glasses-skills@hinty-eu`. Its README says the skills "do not run code on install, send data anywhere or download anything"; the examples are separate apps you build yourself.
- Maker: "Built and maintained by the team behind Hinty Voice Assistant", a glasses app they make. Listed here as the repo's maker, not as a recommendation of that app.

## Before you install any of these
- Use a new scratch folder or a Docker container, a throwaway key, and no real personal data.
- Open the README and LICENSE first, and read every install line before running it.
- Glasses with a camera or microphone capture other people too: follow the maker's own guidance on telling people around you. Never try to hide or turn off a capture light.
- The install prompt in `BUILD-PROMPT.md` walks through this with Claude Code, one repo at a time, asking before each step.

Not affiliated with Mentra, Even Realities, Meta, Ray-Ban, Brilliant Labs, Hinty, Anthropic, OpenAI, Anysphere (Cursor), Google, Apple or GitHub. Options to consider, not an endorsement.
