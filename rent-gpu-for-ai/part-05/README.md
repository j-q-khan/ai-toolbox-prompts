# Rent a GPU for AI, Part 5: rent out your GPU on Vast.ai, the setup, payouts and risks

Files for the video "Vast.ai Hosting: Rent Out Your GPU, the Setup, Payouts and Risks". Facts checked 13 December 2026 from Vast.ai's own host docs (hosting overview, verification stages, understanding verification, how to self-test, host payouts, the tax guide, network health, SSD health) and the repos named. Nothing here was set up, listed or run for the video.

- `vast-ai-host-checklist.md`: the host checklist. The account step, Vast.ai's minimum requirements for a verified host (with the page each comes from), how verification works, the self-test, payouts and taxes, the costs and risks, the network security baseline, how listing and stopping work, and six open-source tools.
- `BUILD-PROMPT.md`: a prompt for Claude Code (or any assistant that can run commands on your computer). It compares a machine against the checklist's minimums, from numbers you type in and, only if you say yes and the machine runs Linux, a few read-only commands, and writes a dated result table. It installs nothing, changes nothing, never touches your router and never asks for a key.

In short: hosting means running a server for strangers. Use a new account only for hosting, a machine that isn't your everyday computer, forwarded ports and your own public IPv4 address (a shared one "cannot be used for hosting"), and, to be verified, Ubuntu Server and Vast.ai's other minimums. Payouts go through Wise, PayPal or Stripe once your balance reaches $20, invoiced on Fridays; the first payout typically takes up to two weeks. Vast.ai: "Market conditions change over time, so earnings cannot be guaranteed." No earnings figures here, on purpose.

Not affiliated with Vast.ai, NVIDIA, Canonical (Ubuntu), Docker or the Moby project, Prometheus, nvtop, Wise, PayPal or Stripe. No referral links.
