# Full code: Claude Code Review: Let Claude Review Every PR First | Rethinking Claude Code Best Practices

The guide's example files, exactly as it gives them, checked 2026-12-23; not run for this video. CODEOWNERS adds one line after the guide's six, /REVIEW.md, because the guide says to add REVIEW.md to CODEOWNERS. REVIEW.md goes at the root of your repo and CODEOWNERS in `.github/CODEOWNERS`. Fill in the brackets and put in your own team as the owner: a wrong owner can block your own merges. CODEOWNERS only blocks a merge once your branch rules require a review from code owners, and on a private repo that needs a paid GitHub plan.

### REVIEW-example.md
```
# Review instructions

Failure in this repo means [the worst thing a bug can cause here,
like "someone sees another user's data"]. That's always Important.

- A claim about behavior needs a file and a line as evidence.
- If a bug is part of a pattern, say so, so every case gets fixed.
- When [this part] changes, check [what broke there last time].
- Skip lockfiles, generated code, and anything CI already checks.
- Style and naming are a Nit. Report five of those at most.
```

### CODEOWNERS-example
```
# .github/CODEOWNERS
/.github/            @your-org/your-team
/.claude/            @your-org/your-team
/scripts/check.sh    @your-org/your-team
/tests/acceptance/   @your-org/your-team
/package.json        @your-org/your-team
/tsconfig.json       @your-org/your-team
# The guide also says to add REVIEW.md (and Claude Approvals' policy file, already under /.claude/)
/REVIEW.md           @your-org/your-team
```
