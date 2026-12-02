#!/usr/bin/env bash
# Sets up the database secrets engine on the throwaway dev server. Test only, fake values only.
# Run it from the bao-postgres-dev folder, which holds compose.yml, init.sql and myapp-db-policy.hcl.
# Not run for the video. Stop and wipe everything afterwards with: docker compose down -v
# To run it again, run docker compose down -v first: rotate-root has already changed the bootstrap password.
set -euo pipefail
trap 'rc=$?; [ "$rc" -eq 0 ] || echo "Stopped with an error. Fix it, then wipe the test setup with docker compose down -v before you run this again." >&2' EXIT
bao() { docker compose exec -T openbao-dev bao "$@"; }

docker compose up -d
docker compose ps
for i in $(seq 1 30); do bao status >/dev/null 2>&1 && break; sleep 1; done
bao status >/dev/null
for i in $(seq 1 60); do docker compose exec -T postgres pg_isready -h 127.0.0.1 -U postgres >/dev/null 2>&1 && break; sleep 1; done
docker compose exec -T postgres pg_isready -h 127.0.0.1 -U postgres

# 1. Turn on the database secrets engine at database/.
bao secrets enable database

# 2. Connect it to PostgreSQL. The host is the Compose service name, postgres, not localhost.
#    OpenBao checks the connection now, so a wrong host or password fails here.
bao write database/config/demo-postgres \
  plugin_name="postgresql-database-plugin" \
  allowed_roles="myapp" \
  connection_url="postgresql://{{username}}:{{password}}@postgres:5432/appdb" \
  username="openbao" \
  password="EXAMPLE-bootstrap-test-only" \
  password_authentication="scram-sha-256"

# 3. Rotate the openbao user's password, so only OpenBao knows it from now on.
bao write -force database/rotate-root/demo-postgres

# 4. The role: what each login gets, and how long it lasts. Always set both times to live.
bao write database/roles/myapp \
  db_name="demo-postgres" \
  creation_statements="CREATE ROLE \"{{name}}\" WITH LOGIN PASSWORD '{{password}}' VALID UNTIL '{{expiration}}'; GRANT SELECT ON ALL TABLES IN SCHEMA public TO \"{{name}}\";" \
  default_ttl="1h" \
  max_ttl="24h"

# 5. The app's policy: it may ask for myapp logins and nothing else.
bao policy write myapp-db - < myapp-db-policy.hcl

echo "Done. Now run ./try-it.sh"
