# Full code: Vast.ai Hosting: Rent Out Your GPU, the Setup, Payouts and Risks

This video's file, written from Vast.ai's host docs and the repos named (checked 2026-12-13), not run. Also in `guide/rent-gpu-for-ai-github/part-05/`.

### vast-ai-host-checklist.md
```
# Rent out your GPU on Vast.ai: the host checklist
Checked 13 December 2026 from the pages in Sources. Nothing here was set up, listed or run for the video. Requirements and rules change: if a line looks different, check the page named next to it.

No earnings figures here, on purpose. Vast.ai's payouts page: "Market conditions change over time, so earnings cannot be guaranteed."

## Before you start
- [ ] Not the computer you use every day. During a rental "the hardware can not be used for any other purposes", to be verified it needs Ubuntu Server ("Desktop editions are not supported"), auto-updates must be off, and "Renters run their own code on your machines, with network access." (docs.vast.ai/host/hosting-overview; docs.vast.ai/host/verification-stages; docs.vast.ai/host/network-health)
- [ ] Dedicated machines only: "Any personal workload, such as … gaming, running your own jobs, or using the machine as a desktop, will automatically fail verification." (docs.vast.ai/host/verification-stages)
- [ ] Linux: "Hosting on Vast will require some Linux knowledge, as you will be maintaining a server." "Vast does not offer support for getting your machine working." (Help from other hosts: Vast.ai's host-only chat channels, linked from the hosting overview.)
- [ ] A new account only for hosting: "You must create a new account for hosting. … A single client and hosting account is not supported."
- [ ] Open the host setup guide (cloud.vast.ai/host/setup/), follow the link to the hosting agreement in its first paragraph, read it, accept it. Your account becomes a hosting account and a Machines link appears.

## Can be used for hosting at all
- [ ] A public IPv4 address of your own (the number the internet reaches you on). "Renters connect directly to the machine over the WAN, so it needs a public IPv4 address with the port range forwarded to it. Machines behind CGNAT or a shared ISP IP cannot be used for hosting." Not sure? Ask your internet provider.
- [ ] Ports forwarded on your router to a LAN address that doesn't change (TCP and UDP). "Clients require open ports to directly connect to the machine for most jobs."

## Minimums to be verified (docs.vast.ai/host/verification-stages)
| Requirement | Minimum |
|---|---|
| GPU | NVIDIA, Maxwell or newer |
| VRAM per GPU | More than 7 GB |
| CUDA version | 11.8 or newer (12.6 or newer on ARM64) |
| GPU models | All identical, no mixed models in one machine |
| PCIe bandwidth | More than 2.85 GiB/s per GPU |
| CPU | x86_64 or ARM64, with AVX; 2 physical cores per GPU |
| System RAM | At least 95% of total GPU VRAM (0.95 x VRAM per GPU x number of GPUs) |
| Download and upload speed | 500 Mbps each |
| Connection | Wired Ethernet, fiber recommended |
| Public IP | Public IPv4 address |
| Forwarded ports | 5 per GPU, 100 per GPU recommended |
| Operating system | Ubuntu Server 22.04 LTS, 24.04 LTS recommended; desktop editions not supported |
| Kernel | Latest security patch level for your Ubuntu release |
| NVIDIA driver | A currently supported release for your GPU (Vast.ai asks for a minimum version) |
| SSH | Keys only, password login disabled; a different key pair for each machine |
| Secure Boot | Disabled |
| Storage | SSD; a dedicated 200 GB drive for Docker container storage; 20 GB free on the root partition |
"Meeting these minimum requirements makes your machine eligible for verification, but does not automatically guarantee verification."

## Verification
- [ ] Automatic: "fully automated with no manual intervention. It depends on your machine's reliability, infrastructure, DLPerf score, and current supply and demand."
- DLPerf: Vast.ai's "scoring function that estimates performance for typical deep learning tasks".
- Why it matters: unverified machines "are filtered out of results by default" in renters' searches.
- "Top-tier AI GPUs are prioritized for verification because demand for them is highest", for example datacenter GPUs and dense builds such as 8x RTX 5090 or 8x RTX 4090.
- Reliability: "Restarting during an active rental does cost you reliability." Schedule a maintenance window first.
- [ ] Run the self-test before you wait (docs.vast.ai/host/how-to-self-test):
  1. Install the vast-cli: `pip install vastai` (github.com/vast-ai/vast-cli).
  2. Your own API key, from your hosting account, kept private: `vastai set api-key YOUR_API_KEY`. Never paste it into a chat, a video or a shared file.
  3. The machine is listed, and "There are no active clients currently renting it."
  4. Run it:
     vastai self-test machine MACHINE_ID
  5. "Test completed successfully." means it passed. If it fails, "The CLI will display detailed reasons for failure. Apply the suggested fixes and rerun the test." It needs "at least three direct open ports" even in its relaxed mode.
- [ ] Optional, to see your listing as a renter does: rent it from a renter account, the way Part 2 of this series shows, check SSH and Jupyter work, then destroy that test instance.

## Payouts (docs.vast.ai/host/payment)
- [ ] Earnings page → Payout Account: connect Wise, PayPal or Stripe. "Direct bank transfers, ACH payments, wire transfers, and SWIFT payments are not available."
- [ ] Your payout account must be able to receive business-to-business payments in your country, fully verified, with no holds.
- $20 minimum: "Your account must accumulate at least $20 USD before an invoice can be generated." Below that, the balance rolls forward.
- "Invoices are generated weekly on Fridays", "generally scheduled to be paid on the following Friday".
- "It typically takes up to two weeks to receive your first payout", plus your provider's own processing time.
- Taxes: "Vast.ai does not automatically withhold taxes." "As an independent contractor, you are solely responsible for tracking your earnings and accurately reporting them in your tax filings." (docs.vast.ai/host/guide-to-taxes)
- Earnings: "Market conditions change over time, so earnings cannot be guaranteed."
- Host fee or commission: not stated on any page read for this checklist. Check the hosting agreement before you accept it.

## The costs and risks you carry
- Power and heat: "Expect that the GPU is going to be used at close to max capacity for the rental period. Ensure that your Internet, power source and heat dissipation systems are all functioning". Work out your own power cost from your card's rated watts and your electricity bill; Vast.ai's pricing guide suggests a Min Bid Price "close to your cost of power when the GPU is under load".
- Internet: renters' downloads and uploads use your connection; you set your own bandwidth price.
- Wear: "Drives are the part of your machine that wears out on their own schedule." Check drive health (docs.vast.ai/host/ssd-health).
- Uptime: "plan to offer 100% uptime for your machine during the rental period."
- Rental end dates: each rental "locks in all of the offer's terms at the time of rental, including pricing, the rental end date". "You must keep the machine available until this date."
- Your network: "Renters run their own code on your machines, with network access."

## Network security baseline (docs.vast.ai/host/network-health)
- [ ] The hosting machine on its own VLAN or behind its own router, "away from personal computers, NAS boxes, cameras, and anything else on your home or office network".
- [ ] Forward only the port range (plus SSH if you manage it from outside). Never a router's DMZ host or "forward all ports". UPnP off.
- [ ] Router and switch admin pages never forwarded, never on default passwords.
- [ ] SSH keys only, a different key for each machine.
- [ ] Never flush the machine's firewall rules: "Docker and the Vast daemon install their own, and instances break without them."

## Listing, and stopping
- [ ] Set an offer end date before you list, "or the offer will remain open indefinitely."
- [ ] Unlisting "prevents new rental contracts entirely, but existing ones continue at their original pricing and rental end dates."
- [ ] Maintenance: wait until every rental has ended, or schedule a maintenance window so renters are warned.
- [ ] Uninstall: Vast.ai's uninstall script, linked from the hosting overview.

## Open-source tools for a dedicated hosting machine (checked 13 December 2026)
- Docker Engine, the Moby project (Apache 2.0): runs each rental in a container. github.com/moby/moby
- NVIDIA Container Toolkit (Apache 2.0): "Build and run containers leveraging NVIDIA GPUs". github.com/NVIDIA/nvidia-container-toolkit
- nvtop (GPL-3.0): the GPU's utilization, memory, temperature and power in the terminal. github.com/Syllo/nvtop
- Prometheus node exporter (Apache 2.0): "Exporter for machine metrics". github.com/prometheus/node_exporter
- NVIDIA DCGM exporter (Apache 2.0): "NVIDIA hardware telemetry for Prometheus." github.com/NVIDIA/dcgm-exporter
- vast-cli (MIT): Vast.ai's command-line tool, with the self-test. github.com/vast-ai/vast-cli

## Sources (checked 13 December 2026)
- Hosting overview: https://docs.vast.ai/host/hosting-overview
- Verification stages (minimum requirements): https://docs.vast.ai/host/verification-stages
- Understanding verification: https://docs.vast.ai/host/understanding-verification
- How to self-test: https://docs.vast.ai/host/how-to-self-test
- Self-test command: https://docs.vast.ai/cli/reference/self-test-machine
- Host payouts: https://docs.vast.ai/host/payment
- Earnings page: https://docs.vast.ai/host/earning
- Tax guide for hosts: https://docs.vast.ai/host/guide-to-taxes
- Optimize your earnings (Min Bid Price): https://docs.vast.ai/host/optimization-guide
- Check SSD health: https://docs.vast.ai/host/ssd-health
- Check network health: https://docs.vast.ai/host/network-health
- Finding & renting (unverified filtered out): https://docs.vast.ai/guides/instances/choosing/find-and-rent
- Rental types FAQ (DLPerf): https://docs.vast.ai/guides/reference/faq/rental-types
- Host setup guide: https://cloud.vast.ai/host/setup/
Not affiliated with Vast.ai, NVIDIA, Canonical (Ubuntu), Docker or the Moby project, Prometheus, nvtop, Wise, PayPal or Stripe. No referral links.
```
