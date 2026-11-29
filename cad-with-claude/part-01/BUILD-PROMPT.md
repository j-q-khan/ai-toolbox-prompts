# Claude build prompt: Fusion 360 with Claude (CAD with Claude, Part 1)

Paste this into a new chat in Claude Desktop, with Fusion's desktop app open, its Fusion MCP Server box ticked, and the Autodesk Fusion connector installed. It makes one small test part from made-up sizes and stops for your OK before it does anything else. Written from Autodesk's help pages and Anthropic's connector listing, checked 2026-11-28. Nothing here was run for the video.

Goal: using the Autodesk Fusion connector, build one 40 mm test bracket in a new Fusion design, and change nothing else.
Steps, in order:
1. Tell me in one sentence whether you can reach Fusion through the Autodesk Fusion connector. If you can't, stop and tell me to open Fusion's desktop app and check that Preferences, General, API, Fusion MCP Server (runs locally on this device) is ticked. Don't try any other way to reach Fusion.
2. List the Fusion tools you can see, one line each, in plain words. Don't use any of them yet.
3. Tell me your plan for the bracket in up to five short steps, and wait for my OK.
4. When I say OK, create a new design named Test Bracket 40mm and build an L-shaped bracket in it: two flat legs, each 40 mm long and 20 mm wide, 4 mm thick, at a right angle, with one 5 mm hole through the middle of each leg.
5. Measure the result and tell me its overall size in millimetres, so I can check it against the sizes above.
Safety: work only in the new design called Test Bracket 40mm. Don't open, change, rename, save over, export or delete any other design. Don't install, download or sign in to anything. If a tool fails, show me the error and stop; don't retry in a loop. Ask before anything you're not sure about.
Output: the tool list, the plan, then a short note of what you built and its measured size.
