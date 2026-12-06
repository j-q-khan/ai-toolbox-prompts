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
