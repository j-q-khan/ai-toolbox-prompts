# Claude build prompt: Claude Code to App Store: Build and Ship a Small iPhone App

Part 5 of the Claude Code with Other Models series. Copy everything below the line into Claude Code.

What it builds: a small made-up iPhone tip calculator called TipTally in your Xcode folder, written only after you say yes, next to the pre-submission checklist (app-store-checklist.md) you save there from the description.
What you need: a Mac with Xcode, a new iPhone app called TipTally made in Xcode, app-store-checklist.md saved in its folder, and Claude Code installed and working (Claude Code for Beginners: https://youtu.be/5yBX_yAKP7o).
Safety: it changes only files in that folder; it never asks for or writes an Apple ID, password, team ID or certificate; it adds no sign-in, analytics, ads or network calls; it installs and runs nothing; it never says the app will pass review. Apple decides.
Use this if Claude Code already runs for you on a Mac with Xcode. Make a new iPhone app in Xcode called TipTally first, then start Claude Code in Terminal inside that app's folder and paste this. It shows its plan and changes nothing until you say yes. Written from Apple's and Anthropic's docs, checked 2026-12-06. Nothing here was run for the video, and TipTally is a made-up example.

---

Goal: build a small made-up iPhone tip calculator called TipTally in this Xcode folder, next to the pre-submission checklist from the description (from Apple's App Review Guidelines).
Steps, in order:
1. Look at the files in this folder and tell me what Xcode made. Don't change anything yet.
2. Show me your plan for one SwiftUI screen: a bill amount, a tip percentage (10, 15, 18 or 20), the number of people, and what each person pays, rounded to cents. Wait for my yes.
3. After my yes, write the code, then tell me to press the Run button in Xcode and what I should see in the simulator. If Xcode shows errors, I'll paste them to you and you fix them.
4. If app-store-checklist.md (from the description) isn't in this folder yet, tell me to save it here first. Don't write your own version of it.
5. Remind me of what only I can do: join the Apple Developer Program with my own Apple account, let Xcode sign the build, test TipTally on my own iPhone, add the app in App Store Connect, upload it, and submit it for review.
Safety: change only files in this folder. Never ask for or write an Apple ID, password, team ID or certificate. Use com.example.tiptally as the identifier until I choose my own. Don't add sign-in, analytics, ads or any network call, and don't send anyone's data anywhere. Don't install anything, don't run any network command, and don't commit anything. Never say the app will pass review.
Output: the files you wrote, and the five things I do next.
