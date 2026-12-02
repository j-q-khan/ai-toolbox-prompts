#!/usr/bin/env bash
# Asks OpenBao for one PostgreSQL login, uses it, renews it, revokes it, and checks it stops working.
# Test only: run it from the bao-postgres-dev folder after setup-db-secrets.sh. Needs jq.
# It never prints the password. Not run for the video.
set -euo pipefail
command -v jq >/dev/null || { echo "try-it.sh needs jq: https://jqlang.org/download/" >&2; exit 1; }
trap 'rc=$?; [ "$rc" -eq 0 ] || echo "Stopped with an error. Any login made here ends with its 15-minute token; wipe the test setup with docker compose down -v" >&2' EXIT
bao() { docker compose exec -T openbao-dev bao "$@"; }

# 1. A short token for the app that may only ask for myapp logins.
#    When this token expires, OpenBao revokes the leases made with it, so these test logins end within 15 minutes.
APP_TOKEN=$(bao token create -policy=myapp-db -ttl=15m -field=token)

# 2. One login, fetched once as JSON, so the username, password and lease ID come from the same answer.
CREDS=$(docker compose exec -T -e BAO_TOKEN="$APP_TOKEN" openbao-dev bao read -format=json database/creds/myapp)
DB_USER=$(jq -r '.data.username' <<<"$CREDS")
DB_PASS=$(jq -r '.data.password' <<<"$CREDS")
LEASE_ID=$(jq -r '.lease_id' <<<"$CREDS")
unset CREDS
echo "Got login $DB_USER with lease $LEASE_ID (password not shown)"

# 3. Log in over 127.0.0.1, so PostgreSQL checks the password, and list the example orders.
docker compose exec -T -e PGPASSWORD="$DB_PASS" postgres \
  psql -h 127.0.0.1 -U "$DB_USER" -d appdb -c 'SELECT id, item FROM orders;'

# 4. Renew: asks for one hour from now, not one hour on top, and never past max_ttl.
bao lease renew -increment=3600 "$LEASE_ID"

# 5. Revoke it now, and wait until OpenBao has dropped the PostgreSQL user.
bao lease revoke -sync "$LEASE_ID"

# 6. The same login should now be refused.
if docker compose exec -T -e PGPASSWORD="$DB_PASS" postgres \
  psql -h 127.0.0.1 -U "$DB_USER" -d appdb -c 'SELECT 1;' >/dev/null 2>&1; then
  echo "Unexpected: the login still works" >&2
  exit 1
fi
echo "Login refused after revoke, as expected."
