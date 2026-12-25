# Full code: NVIDIA NOCA Install: Set Up the Computer Use Agent on Mac, Linux or Windows (WSL2)

The commands from NVIDIA's Quickstart page, in the page's order, typed exactly as the page gives them, not run by us; the numbered # stage lines are ours. Read every line before you use it, and run it only on a spare machine or a VM.

### macOS preparation (Quickstart)
```
brew install docker colima cosign
brew install --cask multipass
colima start
export DOCKER_HOST="unix://$HOME/.colima/default/docker.sock"
```

### Windows: WSL2 preparation, in PowerShell (Quickstart)
```
wsl --install -d Ubuntu
wsl --list --verbose
```

### Linux quick start to a first task, 25 command lines (Quickstart)
```
# 1. Install
export DOCKER_HOST="unix:///var/run/docker.sock"
export NOCA_COSIGN_BIN="$(command -v cosign)"
"$NOCA_COSIGN_BIN" version
NOCA_TAG=v0.0.1
curl -fsSL "https://github.com/NVIDIA/NOCA/releases/download/$NOCA_TAG/install.sh" | NOCA_INSTALL_VERSION="$NOCA_TAG" sh
export PATH="$HOME/.local/bin:$PATH"
noca version
noca credentials configure --backend secret-service
noca credentials doctor
# 2. Gateway
noca gateway start
noca gateway status
# 3. Model routes
read -r -s -p 'NVIDIA API key: ' NVIDIA_API_KEY
export NVIDIA_API_KEY
read -r -p 'Planning model ID: ' PLANNING_MODEL
read -r -p 'Vision-capable general model ID: ' GENERAL_MODEL
noca router provider create --name docs-nvidia --type nvidia --base-url https://integrate.api.nvidia.com --from-existing
noca router route add --alias noca/planning --provider docs-nvidia --model "$PLANNING_MODEL" --timeout 600
noca router route add --alias noca/general --provider docs-nvidia --model "$GENERAL_MODEL" --timeout 600
noca router start
# 4. Virtual machine target
noca vm create --service-tag "$NOCA_TAG"
noca vm list
read -r -p 'Target name from vm list: ' TARGET_VM
# 5. Sandbox
noca sandbox create --name docs-native --base-tag "$NOCA_TAG" --pull-policy always
noca sandbox link docs-native "$TARGET_VM"
# 6. First task (look only)
noca task start docs-native --task-id docs-screenshot-1 --query 'Take a screenshot of the current desktop and describe what is visible. Do not interact with applications or change files on the target.'
```
