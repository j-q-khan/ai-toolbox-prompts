# Full code: OpenBao Transit Secrets Engine: Encryption as a Service

The files from this video, written from OpenBao's official docs (v2.7.3, checked 2026-12-01), for a throwaway test setup on your own computer with made-up values only. Not run for the video.

### 1. compose.yml
```
# Test only: a throwaway OpenBao dev server, fake values only. Unsealed and in memory: everything is lost when it stops.
# Keep it in its own folder, bao-transit-dev. Start: docker compose up -d   Stop and wipe: docker compose down
# No ports: nothing outside the container can reach it.
name: bao-transit-dev
services:
  openbao-dev:
    image: openbao/openbao:2.7.3
    command: ["server", "-dev", "-dev-no-store-token"]
    environment:
      BAO_DEV_ROOT_TOKEN_ID: dev-only-root-token   # fake, dev only; the docs say it must not start with s.
      BAO_TOKEN: dev-only-root-token               # lets bao inside the container talk to the dev server
      BAO_ADDR: http://127.0.0.1:8200              # dev mode has no TLS
```

### 2. orders-app-policy.hcl
```
path "transit/encrypt/orders-app" {
  capabilities = ["update"]
}
path "transit/decrypt/orders-app" {
  capabilities = ["update"]
}

# The app may encrypt and decrypt with its own key, and nothing else: no rotate, no export, no delete.
# Only update, never create: with create on the encrypt path, a typo in the key name would quietly make a new key.
```

### 3. orders-rewrap-policy.hcl
```
path "transit/rewrap/orders-app" {
  capabilities = ["update"]
}

# A rewrap job may move old ciphertext to the newest key version, and nothing else.
# Rewrap never returns plaintext, so this job never sees the data.
```

### 4. transit-setup.sh
```
#!/usr/bin/env bash
# Sets up transit on the throwaway dev server: the engine, one key, two policies and three test ciphertexts.
# Run it from the bao-transit-dev folder, which holds compose.yml, both policy files and transit-helper.sh: bash transit-setup.sh
# Test only, fake values only. Not run for the video. To run it again, start fresh: docker compose down, then bash transit-setup.sh.
set -euo pipefail
TMP=""
trap 'rc=$?; [ -z "$TMP" ] || rm -f "$TMP"; [ "$rc" -eq 0 ] || echo "Stopped with an error; this run saved no file. Start fresh with: docker compose down, then bash transit-setup.sh" >&2' EXIT
bao() { docker compose exec -T openbao-dev bao "$@"; }

docker compose up -d
for i in $(seq 1 30); do bao status >/dev/null 2>&1 && break; sleep 1; done
bao status >/dev/null

# 1. Turn on the transit engine at transit/.
bao secrets enable transit

# 2. One named key for this app, rotating itself every 30 days (the shortest allowed is 1h; 0 turns it off).
bao write transit/keys/orders-app auto_rotate_period=720h

# 3. The app's policy (encrypt and decrypt only) and the rewrap job's policy (rewrap only).
bao policy write orders-app - < orders-app-policy.hcl
bao policy write orders-rewrap - < orders-rewrap-policy.hcl

# 4. Three fake emails, encrypted with a short app token (only the app policy, no default policy). The token is never printed.
#    They go to a temporary file that becomes ciphertexts.txt only when all three worked.
APP_TOKEN=$(bao token create -policy=orders-app -no-default-policy -ttl=30m -field=token)
export APP_TOKEN
TMP=$(mktemp ciphertexts.XXXXXX)
for email in customer-1@example.com customer-2@example.com customer-3@example.com; do
  printf '%s' "$email" | bash transit-helper.sh encrypt >> "$TMP"
done
mv "$TMP" ciphertexts.txt
echo "Done: ciphertexts.txt holds 3 test lines on v1. Next: bash rotate-rewrap.sh ciphertexts.txt"
```

### 5. transit-helper.sh
```
#!/usr/bin/env bash
# Encrypts or decrypts one value with the orders-app key. The text comes in on standard input, never as an argument.
#   printf 'customer-1@example.com' | bash transit-helper.sh encrypt
#   head -n 1 ciphertexts.txt | bash transit-helper.sh decrypt
# Needs APP_TOKEN (see the checklist). Test only, fake values only. Not run for the video.
# Standard input keeps the value off the bao command line; a real app sends it from its own code, not a shell prompt.
# base64 is packing, not encryption: decode on your own machine, never on an online decoder site.
set -euo pipefail
KEY="${TRANSIT_KEY:-orders-app}"
[ -n "${APP_TOKEN:-}" ] || { echo "Set APP_TOKEN first: see the checklist" >&2; exit 1; }

case "${1:-}" in
  encrypt)
    # Pack the input as base64 here, strip line breaks, and pass it as plaintext=- (read from standard input).
    CT=$(base64 | tr -d '\n' | docker compose exec -T -e BAO_TOKEN="$APP_TOKEN" openbao-dev \
      bao write -field=ciphertext "transit/encrypt/$KEY" plaintext=-)
    printf '%s\n' "$CT"
    ;;
  decrypt)
    # One vault:v… line in; OpenBao returns base64, which is unpacked here.
    PT=$(head -n 1 | tr -d '\n' | docker compose exec -T -e BAO_TOKEN="$APP_TOKEN" openbao-dev \
      bao write -field=plaintext "transit/decrypt/$KEY" ciphertext=-)
    printf '%s' "$PT" | base64 -d
    echo
    ;;
  *)
    echo "Usage: bash transit-helper.sh encrypt|decrypt   (the text comes in on standard input)" >&2
    exit 2
    ;;
esac
```

### 6. rotate-rewrap.sh
```
#!/usr/bin/env bash
# Rotates orders-app, rewraps every line of a ciphertext file into a new file, checks it, then retires the older versions.
#   bash rotate-rewrap.sh ciphertexts.txt   (one vault:v… line per line; this file is never changed)
# Run it once per rotation, from the bao-transit-dev folder. Test only, fake values only. Not run for the video.
# Careful: after step 4, anything not rewrapped (backups included) stops opening. The docs say the minimum can be moved back in an emergency.
set -euo pipefail
IN="${1:?Usage: bash rotate-rewrap.sh ciphertexts.txt}"
grep -q . "$IN" || { echo "No lines in $IN" >&2; exit 1; }
OUT="${IN%.txt}.rewrapped.txt"
# Never overwrite an earlier result: once older versions are retired, it may be the only copy that still opens.
[ ! -e "$OUT" ] || { echo "$OUT already exists. Move it first: it may be the only copy that still opens." >&2; exit 1; }
TMP=$(mktemp "$OUT.XXXXXX")
trap 'rc=$?; rm -f "$TMP"; [ "$rc" -eq 0 ] || echo "Stopped with an error. $IN is untouched; check the key with: bao read transit/keys/orders-app" >&2' EXIT
bao() { docker compose exec -T openbao-dev bao "$@"; }

# 1. Rotate: new data now uses the newest version. Old versions stay on the key ring.
bao write -f transit/keys/orders-app/rotate
LATEST=$(bao read -field=latest_version transit/keys/orders-app)

# 2. Rewrap every line into a temporary file, with a 10-minute token that may only rewrap (no default policy). It never sees plaintext.
JOB_TOKEN=$(bao token create -policy=orders-rewrap -no-default-policy -ttl=10m -field=token)
while IFS= read -r line; do
  [ -n "$line" ] || continue
  NEW=$(printf '%s' "$line" | docker compose exec -T -e BAO_TOKEN="$JOB_TOKEN" openbao-dev \
    bao write -field=ciphertext transit/rewrap/orders-app ciphertext=-)
  printf '%s\n' "$NEW" >> "$TMP"
done < "$IN"
unset JOB_TOKEN

# 3. Check: the same number of lines, and every line on the newest version, before anything is retired.
#    If not, the temporary file is removed and nothing changes.
[ "$(grep -c . "$IN")" -eq "$(grep -c . "$TMP")" ] || { echo "Line counts differ; nothing retired." >&2; exit 1; }
if grep -qv "^vault:v${LATEST}:" "$TMP"; then
  echo "Not every line is on v${LATEST}; nothing retired." >&2; exit 1
fi
mv "$TMP" "$OUT"
cat "$OUT"
bao write transit/keys/orders-app/config min_decryption_version="$LATEST"

# 4. Prove it: the first old line should now be turned away as too old. Its plaintext is never printed.
OLD=$(grep -m 1 . "$IN")
if ERR=$(printf '%s' "$OLD" | docker compose exec -T openbao-dev \
  bao write -field=plaintext transit/decrypt/orders-app ciphertext=- 2>&1); then
  echo "Unexpected: the old line still opens" >&2
  exit 1
fi
if ! printf '%s\n' "$ERR" | grep -F 'too old'; then
  printf 'The old line failed for another reason:\n%s\n' "$ERR" >&2
  exit 1
fi
echo "Done: $OUT is on v${LATEST}, and older versions no longer decrypt."
```

### 7. transit-checklist.md
```
# OpenBao transit, encryption as a service: checklist (facts checked 2026-12-01)

To keep a copy: paste this into a plain text editor and save it with a name ending in .md.

## The words
- [ ] Encryption as a service: OpenBao encrypts and decrypts for your app; your app never holds the key.
- [ ] Ciphertext: the scrambled data. Your app stores it; OpenBao "does not store any of this data".
- [ ] base64: any data written as plain letters and numbers. Packing, not encryption: anyone can turn it back.
- [ ] Key version: v1, v2… The ciphertext's prefix says which one locked it (vault:v1:…).
- [ ] Rotate: make a new key version. Rewrap: lock old ciphertext again with the newest version, without showing the plaintext.
- [ ] min_decryption_version: ciphertext older than this stops opening.
- [ ] Data key: a fresh key OpenBao hands you as plaintext and locked by your transit key, for files too big to send.

## 1. The test setup
- [ ] A folder of its own (bao-transit-dev) with compose.yml, both policy files and the three scripts. Dev server only.
- [ ] Shortcut, so you can type bao on its own: alias bao='docker compose exec openbao-dev bao'
- [ ] PowerShell instead: function bao { docker compose exec openbao-dev bao @args }
- [ ] bash transit-setup.sh (starts the server, enables transit, makes orders-app, loads both policies, writes ciphertexts.txt)

## 2. Encrypt and decrypt
- [ ] A short app token: export APP_TOKEN=$(docker compose exec -T openbao-dev bao token create -policy=orders-app -no-default-policy -ttl=30m -field=token)
- [ ] printf 'customer-1@example.com' | bash transit-helper.sh encrypt
- [ ] head -n 1 ciphertexts.txt | bash transit-helper.sh decrypt
- [ ] The app policy has update only, never create (create would make a new key on a typo).
- [ ] Test values only at the prompt: a real app sends data through OpenBao's API, not your shell.
- [ ] Never paste base64 into an online decoder.

## 3. Rotate
- [ ] Rotate: bao write -f transit/keys/orders-app/rotate (rotate-rewrap.sh runs it for you; new data uses the new version; old data still opens)
- [ ] Look at the key: bao read transit/keys/orders-app (version times, never the keys; latest_version; min_decryption_version)
- [ ] auto_rotate_period: at least 1h; 0 turns it off. This setup: 720h (30 days).
- [ ] AES-GCM keys: rotate before about 2^32 (4 billion) encryptions per version. Docs' example: 40 million a day, every 3 months.
- [ ] Leave exportable off: once set, it "cannot be disabled".

## 4. Rewrap and retire
- [ ] bash rotate-rewrap.sh ciphertexts.txt (rotate, rewrap into a new file, check and print every line, then raise min_decryption_version and show the old line turned away)
- [ ] The script won't overwrite an earlier ciphertexts.rewrapped.txt: after a retire it may be your only copy that opens, so move it first.
- [ ] Rewrap every copy you still need, backups included, before raising min_decryption_version.
- [ ] In an emergency, min_decryption_version can be moved back, as long as the old versions still exist.
- [ ] Old copies are then turned away: "ciphertext or signature version is disallowed by policy (too old)".

## 5. Before anything real
- [ ] Never the dev server: it keeps everything in memory and has no TLS.
- [ ] A real OpenBao server (like the Part 2 setup), with TLS.
- [ ] Requests are capped at 32MB (max_request_size); use a data key for big files.
- [ ] Every setting a path takes: bao path-help transit/keys/orders-app/config
- [ ] Done testing? docker compose down (the dev server's data is gone).

Sources: openbao.org/docs/secrets/transit ; openbao.org/docs/api/secret/transit ; openbao.org/docs/concepts/policies ; openbao.org/docs/commands/write ; openbao.org/docs/commands/path-help ; openbao.org/docs/configuration/listener/tcp ; openbao.org/docs/concepts/dev-server
```
