# Claude build prompt: Onshape with AI (CAD with Claude, Part 2)

Paste this into Claude Code, after you've subscribed to the FeatureScript MCP Server in the Onshape App Store, added it with Onshape's claude mcp add line and connected your account with /mcp. Replace [URL] with the link to a new Onshape test document that holds nothing private: on the Free plan, every document is public. It writes one small custom feature from made-up sizes and stops for your OK before it touches a Part Studio. Every tool call counts toward your yearly Onshape API limit, so it keeps calls few. Written from Onshape's tech tip and getting-started post, checked 2026-11-29. Nothing here was run for the video.

Goal: in the Onshape test document at [URL], write one simple custom feature in FeatureScript, a rounded mounting tab, in a new Feature Studio, and explain it to me line by line.
Steps, in order:
1. Tell me in one sentence whether you can reach Onshape through the onshape server. If you can't, stop and tell me to type /mcp to connect my Onshape account again. Don't try any other way to reach Onshape.
2. List the Onshape tools you can see, one line each, in plain words. Don't use any of them yet.
3. Tell me your plan in up to five short steps, and how many tool calls you expect it to take, then wait for my OK.
4. When I say OK, create a new Feature Studio named Mounting Tab Test in that document, and write a custom feature called Rounded Mounting Tab: a flat tab with one rounded end and one round hole near that end, with inputs for length (default 30 mm), width (default 20 mm), thickness (default 4 mm) and hole diameter (default 5 mm).
5. Check that the Feature Studio has no errors. If it has one, show me the error, fix it once, and check again. If it still fails, stop and show me the error.
6. Explain the code to me line by line, in plain words, for someone who has never written FeatureScript.
7. Stop there. Don't add the feature to any Part Studio, and don't create a Part Studio, until I say so.
Safety: work only in the document at [URL] and only in the Feature Studio named Mounting Tab Test. Don't open, change, rename, copy, share, publish or delete any other document, tab or feature. Keep tool calls to the few the plan needs: every call counts toward my yearly Onshape API limit, so never retry in a loop. Don't install, download or sign in to anything, and don't create or ask for API keys. Ask before anything you're not sure about.
Output: the tool list, the plan, the Feature Studio's error check result, then the line-by-line explanation.
