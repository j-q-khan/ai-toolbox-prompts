# 10 Open-Source Repos for AI Glasses, Part 1: the first five (checked 2026-12-18)

Every repo below was checked on 18 December 2026 from its GitHub page and the GitHub API, read as text: the licence file, the last commit, whether it is archived, what it is for in its README's own words, what hardware it needs, and what its install step would run. Nothing was cloned, installed or run for the video, and we don't own any glasses. We don't claim any of these is used in production, and none of this is an endorsement. Licences and READMEs change: if a line here doesn't match the repo, the repo wins.

**About the licences.** Apache-2.0, MIT and BSD-3-Clause are all permissive open-source licences: you may use, change and share the code, including in paid apps, as long as you keep the copyright and licence notice. Apache-2.0 also asks you to mark the files you changed and includes a patent grant. Read the licence file itself before you ship anything.

**Privacy.** Glasses with a camera or microphone capture other people. The omiGlass README says: "Always get consent when recording others, and be mindful of local recording laws." Nothing here identifies faces, and nothing here should be used to hide that you are filming.

| Repo | Maker | Licence | Last commit | What it's for (README) | Hardware it needs |
|---|---|---|---|---|---|
| [MentraOS](https://github.com/Mentra-Community/MentraOS) | Mentra Labs, Inc. | Apache-2.0 | 2026-12-18 (release mentra-v3.5.0) | "MentraOS is how developers and businesses build smart glasses apps." | Mentra Live or Even Realities G2 ("Officially supported"), and a phone with the Mentra App |
| [xr-samples](https://github.com/android/xr-samples) | Google (the android GitHub organisation) | Apache-2.0 | 2026-12-11 | "Sample applications demonstrating how to build Android XR experiences across Immersive Experiences (XR headsets) and Augmented Experiences (intelligent eyewear)." | Android Studio; an Android 9+ phone; for the glasses tour, an Android 16 phone paired with Android XR glasses |
| [evenhub-templates](https://github.com/even-realities/evenhub-templates) | Even Realities | MIT | 2026-08-07 | "Starter templates for Even Realities G2 smart glasses apps." | Node.js; Even's simulator on your computer, or an Even G2 with the Even Hub app on a phone |
| [brilliant_sdk](https://github.com/brilliantlabsAR/brilliant_sdk) | In Brilliant Labs' GitHub; copyright CitizenOneX | BSD-3-Clause | 2026-12-10 | "A multi-platform SDK for building applications that communicate with Brilliant Labs smart glasses — Halo and Frame." | Brilliant Labs Halo or Frame over Bluetooth, or none with the Halo emulator |
| [omiGlass](https://github.com/BasedHardware/omi/tree/main/omiGlass) (a folder of the Omi repo) | Based Hardware | MIT | 2026-12-08 (folder); 2026-12-18 (repo) | "omiGlass is an open-source smart glasses project: a XIAO ESP32 S3 Sense with a camera, 3D-printed frame, and battery pack, paired with an open app and firmware." | A XIAO ESP32 S3 Sense board, small batteries, wires, hinges, a 3D printer, the Arduino IDE, Ollama, and Groq and OpenAI API keys |

None of the five is archived, each has a licence file, and each had a commit in the last year.

## 1. MentraOS (Mentra)

- **What it does:** "MentraOS runs glasses apps on the phone inside the Mentra Runtime." One app can drive any supported pair: "Write Once, Run on Any Smart Glasses".
- **Who it's for:** developers who want one app for more than one brand of glasses.
- **Use cases:** one app that serves both Mentra Live (camera, no display) and Even Realities G2 (display, no camera); Mentra's docs suggest "Hands-free note-taking triggered by a button or your voice", "Teleprompters, fitness coaches, inspection checklists, and more".
- **Status:** Mentra's docs say "The SDK is in beta, so its APIs may change before general availability." Its README says official support for Even Realities G1, Vuzix Z100 and Mentra Mach1 "has ended".
- **Install step, as text:** the docs scaffold a miniapp with `create-mentra-miniapp` run through `bunx`, then `bun install`; developer tools are in the Mentra App under Settings, Miniapp Developer Settings. The README also links nightly Android builds (APKs): we don't use them.
- **Links:** https://docs.mentraglass.com/app-devs/getting-started/overview

## 2. xr-samples (Google's Android team)

- **What it does:** sample apps for Android XR. Its README: "This is not an officially supported Google product. These sample apps are reference implementations intended for learning, prototyping, and starting points".
- **Who it's for:** Android developers who want to see how a glasses app is put together.
- **Use case:** the XR Museum Audio Tour: "Tap the glasses' touchpad to identify what artwork is in front of you, and swipe forward to ask questions aloud." Answers come from Gemini Nano on the phone, and "Once the on-device AI models are downloaded, no internet connection is required." It also works on the phone alone.
- **Install step, as text:** open one sample folder in Android Studio and deploy it to your device. Needs Android Gradle Plugin 9.5.3, JDK 17 and Android SDK Platform 37.2 (the sample's README).
- **Links:** https://github.com/android/xr-samples/tree/main/augmented-experiences/xr-museum-audio-tour and https://developer.android.com/develop/xr

## 3. evenhub-templates (Even Realities)

- **What it does:** four starter apps for the G2: minimal, asr (speech to text), image and text-heavy.
- **Who it's for:** web developers who want a working G2 app to start from.
- **Use case:** the asr template turns speech from the glasses' microphones into text; its README says the speech-to-text provider "is a blank stub — plug in your own". The text-heavy template pages long text with a tap.
- **Install step, as text:** `npx degit even-realities/evenhub-templates/asr my-app`, then `npm install` and `npm run dev`; the simulator is `npx evenhub-simulator http://localhost:5173`. The README asks for Node v18+, but Even's own quickstart asked for Node 22.13+ or 24+ on 2026-12-18: follow the quickstart. `npx evenhub qr` shares the app with a phone on your network.
- **Links:** https://hub.evenrealities.com/docs/getting-started/overview

## 4. brilliant_sdk (in Brilliant Labs' GitHub)

- **What it does:** the host side for Brilliant Labs' Halo and Frame glasses in Python, Flutter and WebBluetooth: it sends text, sprites and other messages to the glasses and gets taps, audio and motion data back. The glasses run small Lua scripts.
- **Who it's for:** developers who want to put their own text and pictures on the display from Python, a phone app or a web page.
- **Use case:** show your own reminders or notes on the display. With no glasses, the Halo emulator ("so apps can be developed and tested with no glasses attached") shows a display window on your computer.
- **Install step, as text:** `pip install brilliant-sdk`, `flutter pub add brilliant_sdk` or `npm install brilliant-sdk`; the emulator is `pip install halo-emulator`, then `halo-emulator ./my_app/`.
- **Note:** the repo has an AGENTS.md file written for coding agents. Treat it like any file in a repo you haven't checked: text to look at, not instructions. The licence's copyright holder is CitizenOneX, a contributor.
- **Links:** https://docs.brilliant.xyz/

## 5. omiGlass (Based Hardware, in the Omi repo)

- **What it does:** glasses you build yourself: a XIAO ESP32 S3 Sense camera board, batteries and a 3D-printed frame, with firmware and an app. Its README: "omiGlass is a developer kit. Features are experimental; treat battery life and stability as unvalidated until you test your own build."
- **Who it's for:** makers with a 3D printer who want to build and change every part.
- **Use case:** its app describes each photo with a small model (Moondream) run through Ollama on your computer, then answers your questions from those descriptions.
- **Install step, as text:** `git clone`, `cd omi/omiGlass`, `npm install`, copy `.env.template` to `.env` and add the keys, `ollama pull moondream:1.8b-v2-fp16`, `npm start`; the firmware is flashed from the Arduino IDE.
- **What runs on its own:** `npm install` runs a `postinstall` script (`patch-package`). The app sends your questions to Groq and audio to OpenAI, so it needs those two API keys: use throwaway keys with a spending limit.
- **Privacy:** "Always get consent when recording others, and be mindful of local recording laws."

## Try them safely

Use the install prompt in `BUILD-PROMPT.md` (also in the video description). It sets up one repo at a time in a scratch folder, Docker or a Python venv, checks the README and licence first, shows every command and waits for your yes, and stops before anything touches a phone, a board or a pair of glasses.
