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
