# Learning Anthropic Rattle: is it for me? (checked 2026-12-22)

Facts from Anthropic's repo, https://github.com/anthropics/rattle, and Claude Code's docs. Nothing here was installed or run. Not affiliated with Anthropic.

## Worth learning if
- [ ] You already know Rust (the guide: "Rattle should feel familiar if you know Rust").
- [ ] You write or review code an AI assistant wrote and want to see where proven-correct code may be heading.
- [ ] You're happy to learn from a research preview: "Not maintained and not accepting contributions."

## Not for you yet if
- [ ] You want a job skill today: it's a research preview, and Anthropic says "Please do not use either for production use cases."
- [ ] You don't know Rust yet: learn Rust first.

## Where to learn it
- [ ] The guide: https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md (start with "Starting without proofs")
- [ ] The reference, for the exact rules: https://github.com/anthropics/rattle/blob/main/rattle/docs/REFERENCE.md
- [ ] The primer for AnTT, the proof language: https://github.com/anthropics/rattle/blob/main/antt/docs/primer.md
- [ ] The examples (a verified expression compiler, zlib and ray tracer): https://github.com/anthropics/rattle/tree/main/rattle/examples

## Start with Claude Code (no build needed to learn)
- [ ] Copy the two skills, https://github.com/anthropics/rattle/tree/main/skills (`rattle` and `antt`), into your own skills folder, `~/.claude/skills/` (Claude Code docs: https://code.claude.com/docs/en/skills).
- [ ] Or open Claude Code inside a copy of the repo: its CLAUDE.md points to AGENTS.md, which sends the assistant to the matching skill.
- [ ] Ask one small question, for example: "Explain the ensures line on the max function in rattle/docs/GUIDE.md, in plain words. Use the repo's docs only. Don't build or run anything."

## To check proofs yourself (rattle/README.md)
- [ ] x86-64 Linux with AVX2, 16 GiB of memory, about 10 GB of disk, gcc, and Bazelisk installed as `bazel`. No Windows or Mac build.
- [ ] Building the compiler from source takes four to six hours and needs rustup and 32 GiB of memory.
- [ ] The docs' first check, from the rattle/ folder after the build: `echo hello | bazel run //tests/programs/cat`
- [ ] On Windows or a Mac: a Linux PC with an x86-64 chip, your own or rented in the cloud, or stay with the docs and Claude.

## When a proof gets stuck
- [ ] The rattle skill: "Open goals are normal" and "expect twenty runs or more."

## Cost and licence
- [ ] Apache License 2.0, no price, when checked on December 22, 2026.
