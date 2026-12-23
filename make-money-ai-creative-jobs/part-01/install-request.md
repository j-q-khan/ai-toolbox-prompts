# Install request: try LosslessCut or auto-editor in a test folder (paste into Claude Code)

Sample clips only, never client footage. Claude Code shows each command and waits for your OK.

I want to try one of these open-source video tools on a short sample clip: LosslessCut (https://github.com/mifi/lossless-cut), a desktop app that trims and joins video without re-encoding, or auto-editor (https://github.com/WyattBlue/auto-editor), a command-line tool that cuts the silences out of a talking video. Ask me which one first. Then fetch that repo's README today and tell me in plain words what my computer needs and whether I already have it; if I don't, give me the official link and stop until I say it's installed. Work only inside a new folder named test- followed by the tool's name, like test-losslesscut, that you create in the place I name. Show me each command before you run it and wait for my OK.

For LosslessCut: download only from the official links in its README (the GitHub releases page, or the paid app stores it names); the README says those are the only official downloads. Don't use any other site. On Windows that is the 7z download; tell me how to unpack it into the test folder. Then explain how to open my sample clip, mark two segments to keep, and export them.

For auto-editor: follow the README's installing page (auto-editor.com/installing) and install it only inside the test folder where it allows that. Run it on the sample clip I give you with the default settings, then once more with `--export resolve` so it writes a DaVinci Resolve timeline instead of a finished video, and once with `--when-active cut --when-inactive nil` so I can see only what it would cut. Tell me to check every cut, because it can clip a quiet word. Don't install the separate online or downloadable auto-editor apps; their assets are under their own licence.

Keep everything on my computer, use only the sample clip I give you (my own footage or a clip I'm allowed to use), and don't sign in to anything or upload any file. When it's working, tell me how to open it or see the result, and the first three things to try. Then tell me how to stop it and delete the test folder.
