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
