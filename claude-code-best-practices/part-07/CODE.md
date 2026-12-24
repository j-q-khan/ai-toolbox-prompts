# Full code: Claude Code Projects: One Session That Starts the Others | Rethinking Claude Code Best Practices

The guide's two Projects prompts, exactly as it gives them, checked 2026-12-23; not run for this video. Fill in the brackets. The project instructions go in Project settings, under General; the task prompt goes in the Project conversation. Both are prompts, so neither is enforced: the guide's limit of three threads is a request.

### project-instructions-example.md
```
This project is for [what it covers, and in which repo].

You're done when scripts/check.sh passes and you've followed .claude/skills/verify/SKILL.md. Include the output when you report back.

[These tests and files] are off limits, because they decide what passes. If one looks wrong, or you can't reach something you need, stop and say what's blocking you instead of working around it.

Ask me before [anything that leaves the repo, like a deploy or a message]. Open a PR when you're done.
```

### task-prompt-example.md
```
Here's what needs to happen:
1. [Task and why]. It's done when [check].
2. [Task and why]. It's done when [check]. It needs the first one, so wait until that's merged.
Propose the threads and wait for my go-ahead. Run three at a time at most, and not two that touch the same files. If one reports back without the output of the check, send it back.
```
