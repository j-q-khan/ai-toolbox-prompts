#!/usr/bin/env bash
# Issues one certificate from the example-dot-com role with a 15-minute token that may only issue.
# Run it from the bao-pki-dev folder after setup-ca.sh. Needs jq. Test only. Not run for the video.
# The private key is saved owner-only and never printed; OpenBao keeps no copy of it.
set -euo pipefail
NAME="${1:-app.example.com}"
command -v jq >/dev/null || { echo "This script needs jq: https://jqlang.org/download/" >&2; exit 1; }
for f in "$NAME.crt" "$NAME.chain.pem" "$NAME.key"; do
  [ ! -e "$f" ] || { echo "$f already exists. Move it first: a key file is the only copy." >&2; exit 1; }
done
umask 077
trap 'rm -f "$NAME.crt" "$NAME.chain.pem" "$NAME.key"; echo "Stopped with an error; nothing kept." >&2' ERR

TOKEN="$(docker compose exec -T openbao-dev \
  bao token create -policy=cert-issuer -no-default-policy -ttl=15m -field=token)"
RESP="$(docker compose exec -T -e BAO_TOKEN="$TOKEN" openbao-dev \
  bao write -format=json pki_int/issue/example-dot-com common_name="$NAME" ttl=24h)"

printf '%s' "$RESP" | jq -er '.data.serial_number'
printf '%s' "$RESP" | jq -er '.data.certificate' > "$NAME.crt"
printf '%s' "$RESP" | jq -er '.data.ca_chain[]' > "$NAME.chain.pem"
printf '%s' "$RESP" | jq -er '.data.private_key' > "$NAME.key"
echo "Saved $NAME.crt, $NAME.chain.pem and $NAME.key"
echo "The key file is owner-only. OpenBao keeps no copy of it. Keep the serial above to revoke."
