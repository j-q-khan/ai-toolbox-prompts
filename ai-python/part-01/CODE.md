# Full code: How to Install Python (2026): Let Claude Code Do It, or Do It Yourself, Then Set Up VS Code

Written from the makers' official docs (checked 2026-12-05), not run for this video.

### 1. python-install-checklist.md
```
# Install Python (2026): the checklist (facts checked 2026-12-05)

To keep a copy: in VS Code, choose File, New File, paste this in, and save it as python-install-checklist.md. Latest Python when checked: 3.15.2.

## Route 1: let Claude Code install it (needs a paid Claude plan)
- [ ] Claude Code is installed (Claude Code for Beginners, Part 2: https://youtu.be/5yBX_yAKP7o)
- [ ] Press Shift+Tab until the status bar says "manual mode on" (new sessions start in auto mode from v2.1.283)
- [ ] Ask: "Install the latest Python for me, then check the version."
- [ ] Before you select Yes, check the command. What to expect:
      Windows: winget install 9NQ7512CXL7T -e --accept-package-agreements --disable-interactivity
      Mac:     brew install python@3.15   (only if Homebrew is already on your Mac)
- [ ] Anything odd: move to No, press Tab, type why

## Route 2: do it yourself, Windows
- [ ] Get the Python install manager from https://www.python.org/downloads/ or the Microsoft Store ("The two versions are identical.")
- [ ] Don't use the old full installer: it "is deprecated since 3.14"
- [ ] Downloaded from python.org: double-click the file and select Install (Store: click Install)
- [ ] Open a new terminal and type: python   (with no Python installed, the latest release installs automatically)
- [ ] Asked to add a folder to your PATH? Optional: say yes, or skip it and type py instead
- [ ] Optional, from Python's docs: py install --configure -y   (runs the configuration checker and accepts all changes)

## Route 2: do it yourself, Mac
- [ ] Download the macOS installer from https://www.python.org/downloads/macos/
- [ ] Double-click the .pkg and keep the default options
- [ ] Double-click Install Certificates in /Applications/Python 3.15/
- [ ] Homebrew instead? Microsoft's VS Code guide recommends it; Python's docs say it isn't maintained by the core Python team. Your choice.

## Check it worked
- [ ] Shut the old terminal and open a new one
- [ ] Windows: python --version     Mac: python3 --version
- [ ] Example output: Python 3.15.2

## VS Code
- [ ] Download from https://code.visualstudio.com (Windows: the User setup is recommended)
- [ ] Extensions icon, search Python, install the one from Microsoft (the extension doesn't include Python itself)
- [ ] File, Open Folder, pick an empty folder
- [ ] File, New File, type the two lines msg = "Roll a dice!" and print(msg), and save it as hello.py
- [ ] Python icon, Environment Managers, the + button (Quick Create makes .venv and selects it)
- [ ] The play button (Run Python File)
- [ ] Example output: Roll a dice!

## The three fixes
- [ ] Windows, python says "command not found" or opens the Store: Start, Manage app execution aliases, switch on Python (default); if already on, switch off and on again
- [ ] Windows, py says "can't open file": the legacy launcher has priority; remove old installs or undo PATH changes (Python's docs, Troubleshooting)
- [ ] Mac, an older python3 answers: that's Apple's /usr/bin/python3; never modify or delete it; open a new terminal and try python3.15 --version

## Handy
- [ ] Windows: py list shows which versions you have and which is current

Sources: docs.python.org (Using Python on Windows; Using Python on a Mac), python.org/downloads, formulae.brew.sh (python@3.15), code.claude.com (permission modes; permissions), code.visualstudio.com (Python tutorial; Python environments)
```

### 2. hello.py
```
# hello.py: the two lines from Microsoft's VS Code Python tutorial (checked 2026-12-05)
# To make it: in VS Code, choose File, New File, save it as hello.py in your folder, and type the two lines below.
# To run it: select the Run Python File play button at the top right of the editor.
msg = "Roll a dice!"
print(msg)
```
