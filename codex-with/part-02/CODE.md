# Full code: Codex with Unity (Codex With, Part 2)

Written from the makers' official docs and code (checked 2026-12-06), not run for this video.

### 1. config-unity.toml
```toml
# config-unity.toml: Codex with Unity, CoplayDev's MCP for Unity v10.3.0 (facts checked 2026-12-06)
# Codex's settings file is config.toml in the .codex folder in your home folder
# (Windows: C:\Users\YOU\.codex\config.toml, Mac and Linux: ~/.codex/config.toml).
# The ChatGPT desktop app, the Codex CLI and the IDE extension all share this one file.
# Step 1, in Unity: Window, MCP for Unity, Settings, pick stdio, then Configure on the Codex row.
#   The add-on then writes the [mcp_servers.unityMCP] section itself. Keep what it wrote.
# Step 2: in that section, add the lines marked ADD. Don't paste a second unityMCP section.
#   Clicking Configure again rewrites the section, so add them again afterwards.
# Step 3: save, quit Codex and open it again, then type /mcp to check.
# Only if Configure fails: paste this whole section (the add-on's docs' stdio lines, as TOML).
# Configure writes the server version that matches the add-on; this fallback may not match.

[mcp_servers.unityMCP]
command = "uvx"
args = ["--from", "mcpforunityserver", "mcp-for-unity", "--transport", "stdio"]
# The add-on's own value: uvx may download the server on its first run (Codex's default is 10).
startup_timeout_sec = 60
# ADD: ask before any tool that isn't marked read-only (Codex docs: the "writes" mode).
default_tools_approval_mode = "writes"
# ADD: keep the run-any-C#-code tool away from Codex, even if its group is switched on.
disabled_tools = ["execute_code"]
# ADD: telemetry off (the add-on's code sends usage data unless this is set).
env = { DISABLE_TELEMETRY = "true" }
# On Windows the add-on already writes an env line with SystemRoot. TOML allows one env
# line per section, so put the switch inside the same braces instead, like this:
# env = { SystemRoot = "C:\\WINDOWS", DISABLE_TELEMETRY = "true" }
```

### 2. unity-codex-checklist.md
```markdown
# Codex with Unity: the checklist (facts checked 2026-12-06)

To keep a copy: in any text editor, make a new file, paste this in, and save it as unity-codex-checklist.md.

## Before you start
- [ ] Codex installed (Codex CLI Install, AI Coding Agents series: https://youtu.be/GypwUYmLOsI)
- [ ] Codex's pricing page lists MCP for Plus, Pro, Business, Enterprise and API key plans (checked 2026-12-06)
- [ ] Unity 2021.3 LTS to 6.x (Unity's own Codex plugin needs 6.0 or later)
- [ ] Git installed: https://git-scm.com/downloads
- [ ] Unity Hub: New project, 3D, name it ball-test, Create project (a test game, not your real one)

## Install the add-on
- [ ] Unity: Window, Package Management, Package Manager, +, Install package from git URL
- [ ] Paste: https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#v10.3.0
- [ ] Setup window: Python and uv green (it guides you if not), then Done
- [ ] Don't configure Codex in its first list yet

## Connect Codex
- [ ] Window, MCP for Unity, Settings: pick stdio
- [ ] Configure on the Codex row only
- [ ] config.toml, in [mcp_servers.unityMCP]: add default_tools_approval_mode = "writes"
- [ ] Telemetry off: DISABLE_TELEMETRY = "true" inside the env braces (or env = { DISABLE_TELEMETRY = "true" } if there's no env line)
- [ ] Bonus: disabled_tools = ["execute_code"]
- [ ] ChatGPT: Settings, Data controls, turn off "Improve the model for everyone"
- [ ] Save, quit Codex and open it again, type /mcp: unityMCP should be listed
- [ ] The add-on's window in Unity says Connected

## Build the game
- [ ] Desktop app: choose the ball-test folder. Terminal: cd ball-test, then codex
- [ ] Ask: Make a small game in this scene: a ball I roll with the arrow keys, a goal at the far end, and a score that goes up each time the ball gets there. After every step, check Unity's messages for errors.
- [ ] Approve each Unity tool when Codex asks
- [ ] Press Play, roll the ball into the goal, watch the score

## Unity's own plugin for Codex (optional, Unity 6.0 or later)
- [ ] Desktop app: Plugins tab, search Unity, Install plugin (+)
- [ ] Or: codex plugin marketplace add Unity-Technologies/unity-agent-plugin
      then: codex plugin add unity@unity-agent-plugin
- [ ] Check: type /unity: in Codex, or codex plugin list

## Codex sees no Unity tools
- [ ] Settings shows stdio? If HTTP, pick stdio and click Configure on the Codex row again
- [ ] Configure rewrites the unityMCP section: add the ADD lines again
- [ ] Package link ends #v10.3.0, not the README's older #v10.0.0
- [ ] Quit Codex and open it again; type /mcp, or codex mcp list in a terminal (add verbose to /mcp for details)
- [ ] First start failing? Keep startup_timeout_sec = 60 (Codex's default is 10)

Sources: learn.chatgpt.com (MCP; pricing), help.openai.com (data controls), github.com/CoplayDev/unity-mcp (README, code, issue 1193), coplaydev.github.io/unity-mcp (install, transports, tools), docs.unity.com (Unity's plugin for Codex, Unity CLI), docs.unity3d.com (Package Manager)
```

### 3. BallGoal.cs
```csharp
// BallGoal.cs: a made-up example for "Codex with Unity" (2026-12-06). Not run for the video.
// Codex writes its own version; compare it with this one, or use this one instead.
// To use it: in Unity's Project window, right-click Assets, Create, C# Script
// (Unity 6: Create, Scripting, MonoBehaviour Script), name it BallGoal, open it,
// replace everything with this, and save.
// Scene: a Plane for the floor; a Sphere named Ball with a Rigidbody and this script;
// a Cube named Goal at the far end, with Is Trigger ticked on its Box Collider. Press Play.
using UnityEngine;
#if ENABLE_INPUT_SYSTEM
using UnityEngine.InputSystem;
#endif

[RequireComponent(typeof(Rigidbody))]
public class BallGoal : MonoBehaviour
{
    public float push = 10f;          // how hard the arrow keys push the ball
    public string goalName = "Goal";  // the goal's name in the Hierarchy

    Rigidbody body;
    Vector3 start;
    int score;

    void Start()
    {
        body = GetComponent(typeof(Rigidbody)) as Rigidbody;
        start = transform.position;
    }

    void FixedUpdate()
    {
        float x = 0f, z = 0f;
#if ENABLE_INPUT_SYSTEM
        var keys = Keyboard.current;
        if (keys != null)
        {
            if (keys.leftArrowKey.isPressed) x -= 1f;
            if (keys.rightArrowKey.isPressed) x += 1f;
            if (keys.downArrowKey.isPressed) z -= 1f;
            if (keys.upArrowKey.isPressed) z += 1f;
        }
#else
        x = Input.GetAxis("Horizontal");
        z = Input.GetAxis("Vertical");
#endif
        body.AddForce(new Vector3(x, 0f, z) * push);
    }

    void OnTriggerEnter(Collider other)
    {
        if (other.gameObject.name != goalName) return;
        score++;
        // back to the start, standing still
#if UNITY_6000_0_OR_NEWER
        body.linearVelocity = Vector3.zero;
#else
        body.velocity = Vector3.zero;
#endif
        body.angularVelocity = Vector3.zero;
        transform.position = start;
    }

    void OnGUI()
    {
        var style = new GUIStyle(GUI.skin.label) { fontSize = 32 };
        GUI.Label(new Rect(20, 20, 400, 60), "Score: " + score, style);
    }
}
```
