# After every restart: unseal checklist (checked against OpenBao 2.7.3 docs, 2026-12-01)
[ ] docker compose ps: openbao is running (Part 2's health check shows unhealthy while sealed; that's normal)
[ ] bao status: Sealed true, Unseal Progress 0/3
[ ] Three different share holders each run bao operator unseal with nothing after it
[ ] Each pastes only their own share, at the hidden prompt
[ ] Never paste a share on the command line, in chat, in a ticket or in a file
[ ] bao status: Sealed false
[ ] Sign in as the everyday admin login, never the root token
[ ] Share holders, by role: 1 ________ 2 ________ 3 ________ 4 ________ 5 ________
[ ] Suspected break-in: bao operator seal, then call three share holders
[ ] Auto unseal later: a permanently deleted seal key means no recovery, even from backups
