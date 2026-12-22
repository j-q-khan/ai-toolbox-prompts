# Claude build prompt: AI News December 2026: Claude Widgets on Your Home Screen and Claude on Apple Watch

Paste this into Claude (the chat app is fine; nothing is installed or run). It helps you decide whether Claude's custom Home Screen widgets or Claude for Apple Watch fit your day, using only Anthropic's own release notes and help pages as of 2026-12-21. Nothing here was set up or run for the video.

Goal: help me decide whether to make a Claude Home Screen widget, use Claude on my Apple Watch, both or neither, and what my first widget should be.
Facts from Anthropic's release notes and help pages, checked 2026-12-21 (plans and limits change, so tell me to check the help pages first):
- Custom Home Screen widgets: beta since December 14, 2026, on Pro, Max and Ultra plans only. iPhone or iPad on iOS/iPadOS 26.4 or later; Android 12 or later with Android System WebView 140 or later. You ask Claude for one in a chat (not incognito), or start from a template in Settings > Widgets. After you tap Allow, a widget can use one connected app, a website, your location (iOS) or Claude, even while the app is shut.
- Making or changing a widget, and each answer it gets from Claude, count toward the plan's usage limits; each widget can ask Claude 30 times a day per device. A widget can't use most finance, health or fitness apps, Claude Docs or Claude Data. Data you type into a widget stays on that device. A timer or reminder on an Android widget doesn't ring.
- Claude for Apple Watch: generally available December 1, 2026, on every plan including Free (Enterprise: off until an owner turns it on). Needs watchOS 26 or later and a paired iPhone with the latest Claude app. You talk; it asks before using a tool ("Allow once", "Always allow", "Decline"). It works without the iPhone on Wi-Fi or cellular, but can't create or change calendar events or reminders, and needs the iPhone nearby to sign in again about every 14 days.
Steps, in order:
1. Ask me three questions, one at a time: which phone and system version I have (and whether I have an Apple Watch and its watchOS version), which Claude plan I'm on, and two or three things I check on my phone many times a day.
2. If my plan or phone can't have widgets, say so plainly in one sentence, and tell me whether the watch app still fits.
3. Suggest one first widget from my answers, and write the exact sentence I should send Claude in a chat to make it. Say how it would count toward my usage limit.
4. If I have a watch that qualifies, give me Anthropic's setup steps in order, and one thing to try out loud first.
Safety: don't ask for passwords, codes or account details. Don't suggest a widget that shows passwords, bank, card or ID numbers. Only Anthropic's facts above; say "Anthropic's help page says" when you quote them.
Output: your three questions first; after my answers, a short verdict, the first widget with its prompt, and the watch steps if they apply.
