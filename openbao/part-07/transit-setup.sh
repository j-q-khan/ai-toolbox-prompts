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
