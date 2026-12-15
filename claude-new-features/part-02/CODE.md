# Full code: Claude Voice Mode in the App: Turn It On, Talk Hands-Free, and Fix It When It's Not Working



### claude-voice-mode-fixes.md
```
# Claude voice mode: turn it on and fix it (checked 2026-12-15)
# Save it: copy this text from the link in the description.
# Windows: paste into Notepad, Save as, set the box called Save as type to All files, name it claude-voice-mode-fixes.md
# Mac: paste into TextEdit, choose Format, Make Plain Text, then save it as claude-voice-mode-fixes.md
# Every step and fix comes from Anthropic's own pages, read on 2026-12-15:
#   Use voice mode: https://support.claude.com/en/articles/11101966-use-voice-mode
#   Voice dictation (Claude Code): https://code.claude.com/docs/en/voice-dictation
# Plans, limits and steps change. If a line here doesn't match the page, the page wins.

## Voice mode or dictation?
- Voice mode: "a full two-way conversation", you speak to Claude, and Claude speaks back. In the Claude app on phone, desktop and web.
- Dictation: "converts your speech to text so you can type prompts by speaking."
- "In Claude Cowork and Claude Code, dictation is available but voice mode isn't."
- Who gets voice mode (checked 2026-12-15): "all plans (Free, Pro, Max, Ultra, Team, and Enterprise)".
- "Voice conversations count toward your regular usage limits based on your subscription plan."
- "Claude Fable is not currently available in voice mode."
- "Support for languages other than English is in beta."

## Phone (iPhone and Android)
- Start: open the Claude app, tap the sound wave symbol next to the microphone icon in the text input field. The first time, choose a voice.
- The microphone icon on its own is dictation; the sound wave is voice mode.
- Change the voice: while in voice mode, tap the gear in the top right (on iPhone, at the bottom left in some chats), then choose a voice and speed.
- Spoken language: Settings, Capabilities, Voice, Spoken language (or Settings, General, Voice, Language). The app's display language doesn't change it.

## Desktop app and the web
- Start: log in, start a new chat, tap the sound wave symbol in the lower right of the chat window.
- Stop: the Stop button in the lower right of the chat window.
- Change the voice: Settings, Capabilities, Voice settings (if Voice isn't there: Settings, General).

## Hands-free or push-to-talk
- Hands-free (default): "Claude listens continuously and responds to natural pauses in your speech." Works best somewhere quiet.
- Push-to-talk: "you hold a button while speaking and release it when you're done." For noisy places.
- Where the push-to-talk switch is: Anthropic's page (checked 2026-12-15) doesn't say, and its two pictures show only the sound wave and Stop buttons. The page's own words are "switch to push-to-talk mode".

## When it isn't working (Anthropic's fixes, in the page's order)
1. Claude mishears you: a quieter place, or switch to push-to-talk. Check that your device's microphone permissions are enabled for Claude. Speak clearly, at a normal pace.
2. Choppy sound or cutting out: check your internet connection; quit other apps that use a lot of your device; check your battery ("voice processing uses more power than text").
3. Claude stops answering: check whether you've reached your usage limits; leave voice mode and enter it again; check your connection.
4. Claude keeps cutting in: pause less between thoughts, or switch to push-to-talk; move somewhere quieter.

## Claude Code: dictation with /voice
- Turn it on: type /voice in Claude Code. It says "Turned on voice mode (hold)", but it is dictation: it types what you say, and Claude answers in text.
- Hold mode (default): hold Space while you speak, let go, then press Enter to send.
- Tap mode: type /voice tap. Tap Space once to start, again to send (three words or more are sent by themselves).
- Turn it off: /voice off.
- Needs a Claude.ai account sign-in. Not available on an Anthropic API key, Amazon Bedrock, Google Cloud's Agent Platform or Microsoft Foundry, and not in cloud or SSH sessions.
- Transcription "does not count toward the limits shown in /usage".

## Claude Code: error messages and fixes (the docs' words)
- "/voice needs a Claude subscription", or /voice isn't available with your provider: sign in with /login. If ANTHROPIC_API_KEY, ANTHROPIC_AUTH_TOKEN, an apiKeyHelper setting or a third-party provider is set, it wins over your sign-in: remove it and restart Claude Code.
- "Voice mode needs a Claude.ai account": run /login to sign in again.
- "Voice mode is disabled by your organization's policy": ask your organization's administrator.
- "Microphone access is denied":
  - Windows: Settings → Privacy & security → Microphone, turn on microphone access for desktop apps, then run /voice again.
  - Mac: System Settings → Privacy & Security → Microphone, turn on your terminal app, then run /voice again.
- "No audio detected from microphone": set the right microphone as the default input and check it isn't muted. Windows: Settings → System → Sound → Input. Mac: System Settings → Sound → Input.
- Nothing happens when you hold Space: if spaces keep appearing, dictation is off, run /voice hold; otherwise switch to tap mode with /voice tap.
- "No speech detected": speak closer to the microphone, cut background noise, and check your dictation language in /config.
- "Voice connection failed": check your network and try again.

## Want Claude Code to talk back?
- Anthropic's /voice only types. VoiceMode is an open-source community project from Failmode (its README: "A Failmode Project"; MIT licence, not made by Anthropic) that adds two-way voice to Claude Code: https://github.com/mbailey/voicemode
- Our video on setting it up: https://youtu.be/bH8Qr4WUpfo
```
