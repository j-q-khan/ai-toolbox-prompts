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
