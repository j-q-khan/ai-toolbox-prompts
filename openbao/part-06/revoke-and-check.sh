#!/usr/bin/env bash
# Revokes one certificate by its serial, then checks the serial is on OpenBao's revoked list.
# Run it from the bao-pki-dev folder, with the serial issue-cert.sh printed. Needs jq. Test only. Not run for the video.
set -euo pipefail
SERIAL="${1:?usage: ./revoke-and-check.sh SERIAL, as issue-cert.sh printed it}"
command -v jq >/dev/null || { echo "This script needs jq: https://jqlang.org/download/" >&2; exit 1; }
bao() { docker compose exec -T openbao-dev bao "$@"; }

bao write pki_int/revoke serial_number="$SERIAL"
if bao list -format=json pki_int/certs/revoked \
  | jq -e --arg s "$SERIAL" 'any(.[]; ascii_downcase == ($s | ascii_downcase))' >/dev/null; then
  echo "Revoked: $SERIAL is on the revoked list."
else
  echo "Not on the revoked list. Check the serial and try again." >&2
  exit 1
fi
