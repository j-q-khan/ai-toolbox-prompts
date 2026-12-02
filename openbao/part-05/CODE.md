# Full code: OpenBao Dynamic Secrets: The Database Secrets Engine with PostgreSQL

The files from this video, written from OpenBao's official docs (v2.7.3) and PostgreSQL's docs (checked 2026-12-01), for a throwaway test setup on your own computer with made-up values only. Not run for the video.

### 1. compose.yml
```
# Test only: a throwaway OpenBao dev server and a throwaway PostgreSQL, fake values only.
# Keep it in its own folder, bao-postgres-dev. Start: docker compose up -d   Stop and wipe: docker compose down -v
# No ports: nothing outside these containers can reach them. The test database sits in a throwaway volume that down -v deletes.
# To start over, always run docker compose down -v first: rotate-root has already changed the bootstrap password.
name: bao-postgres-dev
services:
  openbao-dev:
    image: openbao/openbao:2.7.3
    command: ["server", "-dev", "-dev-no-store-token"]
    environment:
      BAO_DEV_ROOT_TOKEN_ID: dev-only-root-token   # fake, dev only; the docs say it must not start with s.
      BAO_TOKEN: dev-only-root-token               # lets bao inside the container talk to the dev server
      BAO_ADDR: http://127.0.0.1:8200              # dev mode has no TLS
  postgres:
    image: postgres:18.7
    environment:
      POSTGRES_PASSWORD: EXAMPLE-postgres-test-only   # fake; the superuser OpenBao never gets
      POSTGRES_DB: appdb
      POSTGRES_INITDB_ARGS: --auth-host=scram-sha-256 # password checks on 127.0.0.1 inside the container too
    volumes:
      - ./init.sql:/docker-entrypoint-initdb.d/init.sql:ro
```

### 2. init.sql
```
-- Runs once, when the postgres container first starts. Test only, fake values only.
-- A database user just for OpenBao: it may create and drop users, but it is not a superuser.
-- OpenBao rotates this bootstrap password away in step 2, so it stops working after that.
CREATE ROLE openbao WITH LOGIN CREATEROLE PASSWORD 'EXAMPLE-bootstrap-test-only';

-- An example table for the app's logins to view.
CREATE TABLE orders (id serial PRIMARY KEY, item text NOT NULL);
INSERT INTO orders (item) VALUES ('example widget'), ('example gadget');

-- WITH GRANT OPTION lets OpenBao's user pass view-only access on to each new login.
-- Without it, the role's GRANT only warns, and the login gets permission denied.
GRANT SELECT ON ALL TABLES IN SCHEMA public TO openbao WITH GRANT OPTION;
```

### 3. myapp-db-policy.hcl
```
# The app may ask for logins from the myapp role, and nothing else.
path "database/creds/myapp" {
  capabilities = ["read"]
}
```

### 4. setup-db-secrets.sh
```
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
```

### 5. try-it.sh
```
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
```

### 6. db-secrets-checklist.md
```
# OpenBao dynamic database secrets with PostgreSQL: checklist (facts checked 2026-12-01)

To keep a copy: paste this into a plain text editor and save it with a name ending in .md.

## The words
- [ ] Static secret: one password that stays the same until someone changes it.
- [ ] Dynamic secret: a new username and password for every request, each with a lease.
- [ ] Lease: when a login's time is up. OpenBao removes the user when it runs out.
- [ ] Role: the recipe for one kind of login (the statements to run and how long it lasts).
- [ ] Static role: one existing database user whose password OpenBao changes on a schedule. Never the root user you configured.

## 1. The test setup
- [ ] A folder of its own (bao-postgres-dev) with compose.yml and init.sql. Dev server and test database only.
- [ ] A database user just for OpenBao (CREATEROLE, not a superuser), never the postgres superuser.
- [ ] That user holds SELECT WITH GRANT OPTION on the tables the logins may view.
- [ ] docker compose up -d, then docker compose ps shows both containers running.
- [ ] Shortcut, so you can type bao on its own: alias bao='docker compose exec openbao-dev bao'
- [ ] PowerShell instead: function bao { docker compose exec openbao-dev bao @args }

## 2. The connection
- [ ] bao secrets enable database
- [ ] plugin_name="postgresql-database-plugin" (built into OpenBao 2.7.3).
- [ ] connection_url with {{username}} and {{password}}, and the host as the Compose service name (postgres), not localhost.
- [ ] allowed_roles lists the role: it "Defaults to empty (no roles)".
- [ ] password_authentication="scram-sha-256" (needs PostgreSQL 10 or newer).
- [ ] bao write -force database/rotate-root/demo-postgres: the bootstrap password is "no longer accessible" after this.

## 3. The role
- [ ] creation_statements with {{name}}, {{password}} and VALID UNTIL '{{expiration}}', granting SELECT only.
- [ ] default_ttl and max_ttl always set (this video: 1h and 24h). Left out, default_ttl falls back to the server default, 768h (32 days).

## 4. The app
- [ ] A policy with only the read capability on database/creds/myapp. Never the root token in the app.
- [ ] Ask for a login: bao read database/creds/myapp
- [ ] It returns lease_id, lease_duration, lease_renewable, password and username.
- [ ] bao lease renew -increment=3600 LEASE_ID: one hour from now, not on top, capped by max_ttl. Check the lease_duration it returns.
- [ ] bao lease revoke -sync LEASE_ID: the user is dropped; the login is then refused.
- [ ] bao lease lookup LEASE_ID: expire_time and ttl, without a new login.
- [ ] bao lease revoke -prefix database/creds/myapp: every login at once. Needs sudo; admins only.

## 5. Before anything real
- [ ] Never the dev server: it keeps everything in memory and has no TLS.
- [ ] A real OpenBao server (like the Part 2 setup), with TLS.
- [ ] Encrypt the PostgreSQL connection too: the plugin's docs list the sslmode and certificate settings for connection_url.
- [ ] Starting over? docker compose down -v first: rotate-root has already changed the bootstrap password.
- [ ] Done testing? docker compose down -v (the -v deletes the test database's volume)

Sources: openbao.org/docs/secrets/databases ; openbao.org/docs/secrets/databases/postgresql ; openbao.org/docs/api/secret/databases ; openbao.org/docs/api/secret/databases/postgresql ; openbao.org/docs/concepts/lease ; openbao.org/docs/commands/lease ; openbao.org/docs/api/system/leases ; openbao.org/docs/configuration ; openbao.org/docs/concepts/dev-server ; postgresql.org/docs/18/sql-createrole.html ; postgresql.org/docs/18/sql-grant.html
```
