# Full code: OpenBao Unseal and KV Secrets Explained: Unseal Keys, Auto Unseal and Your First Secret

Every command from this video, written from OpenBao's docs for version 2.7.3 (checked 2026-12-01), plus a throwaway dev server for practice and an unseal checklist. Fake values only; test use only.

### 1. Restart it from Part 2's bao folder
```
# The bao folder is the one from Part 2, with docker-compose.yml in it.
cd bao
docker compose restart openbao
```

### 2. A shortcut: type bao on its own
```
# Run this in the bao folder (bash, zsh or Git Bash).
# Every bao command then runs inside the openbao container, where BAO_ADDR is already set.
# The shortcut lasts until this terminal window is shut; run it again in a new one.
# PowerShell instead: function bao { docker compose exec openbao bao @args }
alias bao='docker compose exec openbao bao'
```

### 3. First time only, on a brand-new server: init
```
# Skip this if your server is already initialized (Part 2 ran it): init works only once per server.
# bao status on a new server shows Initialized false.
bao operator init
# It prints five unseal keys (the shares) and a root token, and this is the only time you see them.
# Copy each one into a password manager straight away, never into this folder, a chat or Git.
# Give each share to a different person you trust.
```

### 4. Check it and unseal it
```
bao status
# Example output after a restart: Sealed true, Unseal Progress 0/3. That's normal.
bao operator unseal
bao operator unseal
bao operator unseal
# Run unseal three times, and each time paste a different share at the hidden prompt.
# Never type a share after the command: it would stay in your shell history.
bao status
# Example output: Sealed false.
```

### 5. Sign in as your everyday admin, not the root token
```
bao login -no-print -method=userpass username=admin
# This is the admin login Part 2 makes; it asks for the password at a hidden prompt.
# -no-print keeps the token off the screen. No output means it worked.
# Root token from init still around? Part 2 shows how to make the admin login, test it, then revoke root.
```

### 6. Emergency: lock it straight away
```
bao operator seal
# Example output: Success! OpenBao is sealed.
# It throws the root key out of memory; it stays sealed until three share holders unseal it again.
# Needs a login with root-level rights, like Part 2's admin policy.
```

### 7. Switch on version 2 of KV at secret (a real server, once)
```
bao secrets enable -path=secret -version=2 kv
# Example output: Success! Enabled the kv secrets engine at: secret/
# An error that something already exists at secret/ usually means a dev server, where it's already on.
```

### 8. Save, change and get a fake secret
```
bao kv put -mount=secret app/config username=demo password=example-pass-v1
bao kv put -mount=secret app/config username=demo password=example-pass-v2
bao kv get -mount=secret app/config
bao kv get -mount=secret -version=1 app/config
# put saves the whole secret as a new version, so include every field each time.
# To change one field and keep the rest (this makes version 3):
# bao kv patch -mount=secret app/config password=example-pass-v3
# Fake values only: anything typed on the command line stays in your shell history.
```

### 9. A real password, at a hidden prompt (bash or Git Bash)
```
# Run these three lines one at a time, in the bao folder.
# password=- takes the value from standard input, so it never appears on the command line or in your history.
# The pipe needs exec -T, so this uses the full docker compose command, not the shortcut.
printf 'Password: '; stty -echo; read -r PW; stty echo; echo
printf '%s' "$PW" | docker compose exec -T openbao bao kv put -mount=secret app/config username=demo password=-
unset PW
```

### 10. Delete, undelete, destroy, and see the history
```
bao kv delete -mount=secret app/config
bao kv undelete -mount=secret -versions=2 app/config
bao kv destroy -mount=secret -versions=1 app/config
bao kv metadata get -mount=secret app/config
# delete hides the newest version (here 2) and keeps its data; undelete brings it back.
# destroy wipes version 1's data for good. There's no undo: check the number first.
# metadata get lists every version, with deleted and destroyed marks, and no values.
# OpenBao keeps 10 versions per secret by default; to keep more for this one:
# bao kv metadata put -mount=secret -max-versions=20 app/config
```

### 11. Auto unseal later: watch the seal health check
```
docker compose logs openbao
# With an auto unseal seal, OpenBao tests the seal every 10 minutes by default
# and writes a warning to its server log when the test fails.
# Never delete the seal's key: the docs say the server then can't be recovered, even from backups.
```

### 12. bao-dev/compose.dev.yml (a throwaway dev server, learning only)
```
# Practice only: in memory, starts unsealed, KV version 2 already on at secret/.
# Everything is lost when it stops. Never put a real secret in it.
# Keep it in its own folder, bao-dev, never in Part 2's bao folder, so Compose never mixes it with your real server.
# Start: docker compose -f compose.dev.yml up -d    Stop and wipe: docker compose -f compose.dev.yml down
name: bao-dev
services:
  openbao-dev:
    image: openbao/openbao:2.7.3
    command: ["server", "-dev", "-dev-no-store-token"]
    environment:
      BAO_DEV_ROOT_TOKEN_ID: dev-only-root-token   # fake, dev only; the docs say it must not start with s.
      BAO_TOKEN: dev-only-root-token               # lets bao inside the container talk to the dev server
      BAO_ADDR: http://127.0.0.1:8200              # dev mode has no TLS
    # No ports: nothing outside the container can reach it. No volumes: nothing is kept.
```

### 13. bao-dev/kv-practice.sh (runs against the dev server only)
```
#!/usr/bin/env bash
# Practise KV version 2 on the throwaway dev server. Fake values only; test use only.
# Run it from the bao-dev folder after: docker compose -f compose.dev.yml up -d
set -euo pipefail
run() { docker compose -f compose.dev.yml exec -T openbao-dev bao "$@"; }
for i in $(seq 1 30); do run status >/dev/null 2>&1 && break; sleep 1; done
run status
run kv put -mount=secret app/config username=demo password=example-pass-v1
run kv put -mount=secret app/config username=demo password=example-pass-v2
run kv get -mount=secret app/config
run kv get -mount=secret -version=1 app/config
run kv delete -mount=secret app/config
run kv undelete -mount=secret -versions=2 app/config
run kv destroy -mount=secret -versions=1 app/config
run kv metadata get -mount=secret app/config
echo "Done. Stop and wipe the dev server with: docker compose -f compose.dev.yml down"
```

### 14. unseal-checklist.md (roles only, never names, never a key)
```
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
```
