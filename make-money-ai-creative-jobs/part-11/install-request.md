# Install request: try Piper in a test folder (paste into Claude Code)

Made-up text only: never a client's script while you're testing. Claude Code shows each command and waits for your OK. Your own voice, captured in Ardour or Audacity, stays the main path; Piper is for drafts, or where a client asks for a synthetic voice.

I want to try Piper (https://github.com/OHF-Voice/piper1-gpl), an open-source text-to-speech engine from the Open Home Foundation that runs on my own computer, for draft voice-overs. Fetch its README, docs/CLI.md, docs/LICENSING.md and docs/COMMERCIAL_USE.md today and tell me in plain words what my computer needs and whether I already have it; if something is missing, give me the official link and stop until I say it's installed. Work only inside a new folder named test-piper that you create in the place I name. Show me each command before you run it and wait for my OK.

Install it only the way the README says (`pip install piper-tts`), inside a Python virtual environment in the test folder, and nothing from any other site.

Before downloading any voice: show me the English voices listed on docs/COMMERCIAL_USE.md and their dataset licences, and let me pick one. Prefer one marked CC0 or public domain that asks nothing of me; if I pick a CC BY one, or any voice fine-tuned from hifi_tts_92 (which needs a credit to the Hi-Fi TTS dataset whatever its own card says), tell me what credit it needs. Never download en_US-lessac or any voice fine-tuned from lessac or ryan, even though the CLI docs use en_US-lessac-medium as their example, because Piper's own licensing page says the lessac base excludes commercial use. Download the voice I pick with `python3 -m piper_tts.download_voices <voice> --data-dir` pointing at the test folder, then open the MODEL_CARD beside it and show me its Dataset and Training lines. If the Training line says "Finetuned from U.S. English lessac voice", stop: that copy does not qualify, and tell me so.

Then make one short sample, test.wav, inside the test folder, from this made-up line: "Spring is here, and so are the open roads." Keep the MODEL_CARD next to the voice files.

Keep everything on my computer. Never train, clone or imitate anyone's voice, never use anyone else's audio, and don't sign in to anything or upload any file. When it's working, tell me the voice I installed, its licence and the credit it needs (if any), and how to remove the virtual environment and delete the test folder.
