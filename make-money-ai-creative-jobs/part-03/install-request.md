# Install request: try ComfyUI or Revideo in a test folder (paste into Claude Code)

Sample product photos only, never a person's face and never client files. Claude Code shows each command and waits for your OK.

I want to try one of these open-source tools for product ad shots: ComfyUI (https://github.com/Comfy-Org/ComfyUI), which makes pictures and short clips on my own computer from linked boxes called a workflow, or Revideo (https://github.com/midrender/revideo), which renders videos from code, so one ad layout can be rendered again with a new hook line. Ask me which one first. Then fetch that repo's README today and tell me in plain words what my computer needs and whether I already have it (for ComfyUI, that includes a graphics card and how much video memory it has); if I don't, give me the official link and stop until I say it's installed. Work only inside a new folder named test- followed by the tool's name, like test-comfyui, that you create in the place I name. Show me each command before you run it and wait for my OK.

For ComfyUI: use the install route the README recommends (Comfy Desktop, from the official link in the README), or the Windows Portable build from the GitHub releases page if I ask. Don't use any other download site. Don't add custom nodes; they run code. Before I load any model, tell me its licence and whether it allows commercial use, and skip any that don't. Then show me how to turn one sample photo of a product I own into a picture of it on a desk, and where the result is saved.

For Revideo: follow the README (`npm init @revideo@latest`) inside the test folder only. Set DISABLE_TELEMETRY=true before any render, so it doesn't count my renders. Make one upright ad layout with a hook line and my sample product photo, then render it twice with two different hook lines, and show me where the video files are.

Keep everything on my computer, use only a sample photo of a product I own, never a person's face or voice, and don't sign in to anything or upload any file. When it's working, tell me how to open it or see the result, and the first three things to try. Then tell me how to stop it and delete the test folder.
