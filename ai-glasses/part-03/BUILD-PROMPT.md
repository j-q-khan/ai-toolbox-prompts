# Build prompt: check an AI glasses project before you install it (2026-12-18)

Use this in Claude Code. It only reads public GitHub pages as text; it installs nothing, clones nothing and runs none of the project's code, and it writes one file in the folder you choose.

Goal: before I install a community project for A.I. glasses (for example one that connects Claude Code to my glasses), check it from its own GitHub page and tell me plainly whether it's safe for me to try.
Steps, in order:
1. Ask me for the project's GitHub link and which glasses and computer I have. Wait for my answer.
2. Fetch the project's README, its LICENSE file and its repository record from the GitHub API, as text only. Don't clone, install or run anything. If a page won't load, say so and don't guess.
3. Tell me, quoting the README: what it does, which glasses and computer it needs, who made it (the name they use), its licence in one plain sentence, and the date of its last change.
4. Look for these in the README and config examples, and quote each one you find: settings that skip Claude Code's permission checks (such as bypassPermissions or dangerously-skip-permissions), anything that runs shell commands by voice, anything that sends camera or microphone data off my phone or computer, any public tunnel or relay, any API key it needs, and any feature that identifies people by face. If it identifies people by face, stop and tell me not to use it.
5. Tell me whether the glasses maker supports it or it's a community project, and whether installing it needs Developer Mode or a code scanned in the glasses app.
6. Save it all as project-check.md in the folder I name, with the date you fetched the pages at the top. Ask before writing if the file exists.
Safety: read only; write only that one file; don't sign in to anything and don't run any other command.
Output: project-check.md, then a two-line verdict: try it, try it with these changes, or skip it, and why.
