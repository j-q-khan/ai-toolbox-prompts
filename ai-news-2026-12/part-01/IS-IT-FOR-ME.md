# Anthropic Rattle: is it for me? (checked 2026-12-21)

Facts from Anthropic's repo, https://github.com/anthropics/rattle. Nothing here was installed or run. Not affiliated with Anthropic.

## What it is
- [ ] Rattle is "a Rust-like, dependently-typed language". Functions carry `requires` and `ensures` contracts (what a function assumes and what it guarantees), and proofs are written in AnTT, the repo's proof assistant.
- [ ] A checker confirms the proofs; the README says verification goes "all the way down to their executable's bytes running on the target processor".
- [ ] Published in mid-December 2026. No Anthropic post or release date was found.

## It may be for you if
- [ ] You write or review code that an AI assistant wrote, and want to see where proven-correct code may be heading.
- [ ] You know Rust (the guide: "Rattle should feel familiar if you know Rust").
- [ ] You're curious about formal verification and happy to learn from a research preview.

## It's not for you yet if
- [ ] You need something for production. Anthropic: "Please do not use either for production use cases."
- [ ] You need support or fixes. Anthropic: "Research preview. Not maintained and not accepting contributions."
- [ ] You need audited security. Anthropic: "Rattle is not security audited".
- [ ] You're on Windows or a Mac with no Linux machine: "Rattle only supports x86-64 Linux."
- [ ] You're new to programming or don't know Rust.

## What you need to use it (rattle/README.md)
- [ ] x86-64 Linux with AVX2, 16 GiB of memory, about 10 GB of disk, network access, gcc, and Bazelisk installed as `bazel`.
- [ ] Building the compiler from source takes four to six hours and needs rustup and 32 GiB of memory.

## Know the limits
- [ ] "AnTT and Rattle both have known holes, and there may be more."
- [ ] The front end (Rattle source to MIR) is trusted, not verified.
- [ ] The proofs end at a model of x86 and Linux "whose match with the real ones is tested, not proved".
- [ ] A proof shows the code keeps its contract. If the contract asks for the wrong thing, the wrong thing is proven.
- [ ] The verified zlib's speed (about 1.5x libdeflate) is from Anthropic's "preliminary benchmark".

## Cost and licence
- [ ] Apache License 2.0, no price, when checked on December 21, 2026.

## Where to start
- [ ] The guide: https://github.com/anthropics/rattle/blob/main/rattle/docs/GUIDE.md (start with "Starting without proofs").
- [ ] The threat model: https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md
