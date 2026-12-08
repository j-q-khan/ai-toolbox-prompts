# Claude build prompt: Manus credit tracker (AI Agent Apps, Part 1)

Paste this into Claude (claude.ai, any plan). It builds one HTML page, a Manus credit tracker, that runs in your browser and keeps everything on your computer. Written 2026-12-08 from Manus's help pages, not run. The plan numbers are what Manus's help centre said when checked on December 8, 2026; change them in the page if your plan differs.

Build me a single HTML file called manus-credit-tracker.html: a credit tracker for the Manus agent app. Plain HTML, CSS and JavaScript in one file, no libraries, no internet needed, and it saves my entries in the browser's localStorage so they're still there next time.

What it does:
1. At the top, a plan picker with two choices: "Free: 300 credits a day" and "Pro: 4,000 credits a month". Let me edit both numbers, because Manus's help centre says Pro is "starting from" 4,000 credits and my plan may differ.
2. A form to log a task: the date (today by default), a short name, the mode I used (Manus 2.0 Max, Manus 2.0, Manus 2.0 Lite or Manus Flex), and the credits it used, which I copy from Manus myself.
3. A table of every task I've logged, newest first, with a delete button on each row.
4. A box that shows what's left: on Free, today's credits used and what's left of the daily amount; on Pro, this month's credits used and what's left of the monthly amount. Turn the box amber below 20 percent and red at zero.
5. A small summary of average credits per task for each mode, so I can see which mode costs me most. Label it "Your own log, not Manus's prices".
6. A button to export the log as a CSV file, and one to clear everything, which asks me to confirm first.

Rules: never ask for or store a Manus password, email or API key; it's a manual log and doesn't connect to Manus. Use large, readable text and make it work on a phone screen. Put a line at the bottom: "Plan numbers from Manus's help centre, checked December 8, 2026. Manus says a task's credits depend on its complexity and duration."
