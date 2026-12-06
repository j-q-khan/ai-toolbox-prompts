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
