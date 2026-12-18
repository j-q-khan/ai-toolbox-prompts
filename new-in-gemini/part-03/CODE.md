# Full code: Gemini Agent: The New Agent in the Gemini App, Who Gets It Free and Your First Errand



### first-errands.md
```
# First errands for the new Gemini agent (facts checked 2026-12-18)

Five safe first errands and the morning rundown request, each with what to check before you approve.
Every rule below comes from Google's own pages, read on 2026-12-18. Google says the agent is
rolling out gradually; if a step here doesn't match what you see, Google's page wins.

- Agent help:       https://support.google.com/gemini/answer/19051148?hl=en
- Permissions help: https://support.google.com/gemini/answer/18766567?hl=en
- Release notes:    https://gemini.google/release-notes/?hl=en (entry 2026.12.14)

NOTHING HERE WAS RUN. These are prompts to paste, written from Google's pages.
Every errand drafts, lists or suggests. None of them sends, books, buys or calls.

## Can I use it? (Google's words, checked 2026-12-18)
- "Rolling out free of charge in English in the U.S., Canada, and Australia, plus French in
  Canada and Korean in South Korea, for people 18+ with personal Google accounts" (release notes).
- Not with "a work, school, or supervised Google Account" (agent help).
- "We're releasing this experience gradually, so it may not be available to you just yet."
- Where: "From the sidebar, click Agent." First time: a one-time setup that turns on tasks and
  connects Gmail, Calendar and Drive. If you pick "Not now", Google says the conversation
  "stays read-only until you complete setup".

## When it asks (Google's words)
- "Before Gemini sends an email, updates a calendar event, or interacts with a website on your
  behalf, it will ask for your permission. Choose Don't allow, Allow once, or Always allow"
- Allow once: "Approves the action for this specific step only. Gemini will ask again next time."
- Always allow: "Approves the action for the current thread and all future task threads."
- Even on Allow, it asks before "sharing sensitive info with a website or app, sending emails,
  or permanently deleting data" (permissions help).
- But the permissions page also says: "By default, actions for certain Google Connected Apps, like
  Google Workspace, Gemini Notebook, and YouTube Music, are set to 'Allow' to reduce interruptions."
  So Google's two pages don't agree on whether a calendar change asks first. To make it ask every
  time: on the sidebar, click Customize, then Connectors (no Customize? click More first), click
  the connected app, then the service (like Google Calendar), and under "Available actions" pick
  "Always ask" (permissions help).
- Our suggestion (not Google's): answer "Allow once" until you know how it behaves.

---

## The morning rundown request
Google says the agent gives "a personalized morning rundown based on your Gmail and Google
Calendar, including schedule conflicts and upcoming priorities". To shape it, tell it in plain words:

    Each morning, keep my rundown to five lines: today's calendar, any clashes,
    and emails that need a reply today. Leave out newsletters and deliveries.

Check before you approve:
- It only lists and summarises; nothing should be sent or changed.
- If it suggests moving a meeting, say no for now: the request only asks for a summary. Google's
  pages don't agree on whether a calendar change asks first (see "When it asks").

## Errand 1: the next two days (the one in the video)

    Look at my email and calendar for the next two days. Tell me the three things
    I shouldn't miss, and draft a reply to the most urgent email, but don't send it.

Check before you approve:
- The reply should be a draft. Open Gmail, then Drafts, and look at it there.
- Check the names, dates and times it quotes against the real email.

## Errand 2: put an email's dates on your calendar

    Find the school email about the trip this month and list every date in it.
    Suggest calendar events for them, but ask me before you add any.

Check before you approve:
- Each event's date, time and title against the email.
- This changes your calendar. Your prompt tells it to ask first, but Google's pages don't agree on
  whether a calendar change asks by default, so set Calendar to "Always ask" first (see "When it
  asks"). When it asks, pick "Allow once" for each.

## Errand 3: compare prices without buying

    Compare prices for a 2-slice toaster under $40 from three well-known stores.
    Give me a table with the store, price and delivery time. Don't buy anything
    and don't sign in anywhere.

Check before you approve:
- If it asks to use a website, that's normal: Google's agent help page says it asks before
  interacting with one.
- If it asks you to sign in or pay, say no: this errand never needs it.

## Errand 4: tidy what needs a reply

    Find emails from the last week that ask me a question and that I haven't answered.
    List them with the sender and one line each. Don't reply, archive or delete anything.

Check before you approve:
- Nothing should move. Deleting for good is on Google's "always asks" list.

## Errand 5: a weekly check, on a schedule
Google's own example of a schedule in the agent chat:

    Every Monday at 8 AM, summarize unread emails from my child's school

Check before you approve:
- Find it later in the sidebar under "Scheduled", where Google says you can pause it.
- The summary posts back into your agent chat.

---

## Stop it, quiet it, delete it (Google's agent help page)
- Stop a running task: click the icon at the top of the screen to open Activity, then "Stop".
- Quiet one topic: tell it, for example "Don't send me updates about package deliveries."
- All check-ins off: Settings (bottom), then Task settings, then turn "Get proactive help" off.
- Delete the agent chat: Settings, then Task settings, then "Delete your agent chat history", then Delete.
  This removes its past messages and proactive updates, schedules made in the agent chat and
  background subtasks. It does not remove files Gemini made in Drive, Docs or Sheets, or saved
  remote browser data (delete that separately in Settings).
- Point at one answer: hover over it, click "Reply"; Google says this "will quote that response
  in your next prompt".

## Limits (Google's words)
- "This experience shares the same compute-based usage limits as tasks in Gemini (including the
  limit of up to 15 concurrent running tasks). Higher Google AI plans provide higher usage
  limits and more frequent proactive updates."
```
