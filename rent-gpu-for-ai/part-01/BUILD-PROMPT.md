Use this in Claude Code or any A.I. assistant that can run commands on my computer. Written from the pages in the checklist's Sources, checked 2026-12-13. Nothing here was run for the video.

Goal: get ready to rent a GPU on Runpod for ComfyUI, on my own computer first: a strong password, a cost sheet for my own numbers, and the checklist, so that on Runpod I only click through it and then stop and terminate the pod.
Steps, in order:
1. Make a new empty folder called `runpod-comfyui` in my home folder, and work only inside it. Tell me its full path.
2. Check Python 3 is installed, read-only (`python --version` or `python3 --version`). If it isn't, stop and tell me where to get it (https://www.python.org/downloads/). Don't install anything.
3. Make a random 20-character password with Python's `secrets` module (letters and digits only) and save it to `runpod-comfyui/comfyui-password.txt`. Tell me the file's path, not the password. It's for COMFYUI_PASSWORD only, which needs at least 12 characters; I won't reuse it anywhere.
4. Ask me four numbers: the hourly price I see on Runpod for my GPU, the hours I plan to run it, the volume disk size in GB the template shows, and the days the pod might sit stopped before I terminate it. Then write `runpod-comfyui/cost-sheet.md` with: running cost = price x hours; stopped storage = disk GB x $0.20 per GB a month x days / 30 (Runpod's stopped volume-disk rate, checked 2026-12-13); and the total. Label every number as an estimate from my inputs.
5. Copy `runpod-comfyui-checklist.md` (it comes with this prompt, in the files linked from the video's description; if you can't find it, ask me for its path) into `runpod-comfyui/`, and print its "Stop paying" section to me.
6. Print the official template link from the checklist and remind me: Edit Template, Environment Variables, COMFYUI_PASSWORD; save my pictures before Terminate; Stop, then Terminate; check the Pods page shows no pod.
Safety: work only inside `runpod-comfyui`. Never ask for, read or store a Runpod API key or any other key. Don't sign up, rent, start or connect to anything, and don't download any model. If a step fails, stop, say what failed and leave nothing half-written outside the folder.
Output: the folder path, the cost sheet, and the "Stop paying" steps.
