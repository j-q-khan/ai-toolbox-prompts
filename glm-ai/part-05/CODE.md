# Full code: GLM 5.2 with Hermes Agent: Set Up the Z.ai Provider

This video's files, written from the pages in Sources (checked 2026-12-30), not run. The .env line is the providers table's variable name in the page's own `.env` form, with our placeholder; the commands are `hermes config set` from Hermes's CLI docs with the providers table's `zai` and Z.ai's model id `glm-5.2`. There is no config.yaml file here: Hermes's docs show no zai form of it, so the two commands write those settings for you. To add the .env line: first run hermes config env-path in a terminal (PowerShell on Windows, Terminal on a Mac) to see where your .env file is. Hermes's providers page gives ~/.hermes/.env, its install page gives %LOCALAPPDATA%\hermes\ as the Windows script install's data folder, and the desktop app keeps its own folder, so use the path the command prints. On Windows, in PowerShell, run notepad followed by that path in quotes; Notepad offers to create the file if it isn't there. Add the line at the end, on its own line, with your key in place of your-glm-key (no spaces, no quote marks), then choose File, Save; if you ever use Save As, set "Save as type" to "All files" so it stays .env and doesn't become .env.txt. On a Mac, in Terminal, run open -e followed by that path (if the file doesn't exist yet, run touch followed by the same path first), which opens it in TextEdit as plain text; paste the line, put your key in place of your-glm-key, and save. The .hermes folder is hidden: in Finder, or a Save dialog, press Shift-Command-G and type ~/.hermes, and press Shift-Command-. (full stop) to show hidden files like .env. If the file already has a GLM_API_KEY line, change its value instead of adding a second line. Don't type the key into a command, and don't keep a copy of the filled-in line anywhere else. To set the provider and model: run the lines in hermes-zai-commands.txt one at a time, top to bottom, in the same terminal (PowerShell on Windows, Terminal on a Mac); none of them shows your key. The two hermes config set lines write model.provider and model.default to config.yaml for you, and the docs say setting the provider also removes a base_url left over from another provider, so there's nothing to edit or save by hand. hermes status then shows the provider and model.

### 1. hermes-env-line.txt
```
GLM_API_KEY=your-glm-key
```

### 2. hermes-zai-commands.txt
```
hermes config env-path
hermes config set model.provider zai
hermes config set model.default glm-5.2
hermes status
```
