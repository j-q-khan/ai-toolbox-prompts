# Full code: OpenBao PKI Secrets Engine: Run Your Own Certificate Authority

The files from this video, written from OpenBao's PKI docs (checked 2026-12-01), for a throwaway dev server with made-up values only. Not run for the video.

### 1. compose.yml
```
# Test only: a throwaway OpenBao dev server, fake values only. Unsealed and in memory: everything is lost when it stops.
# Keep it in its own folder, bao-pki-dev. Start: docker compose up -d   Stop and wipe: docker compose down
# No ports: nothing outside the container can reach it.
name: bao-pki-dev
services:
  openbao-dev:
    image: openbao/openbao:2.7.3
    command: ["server", "-dev", "-dev-no-store-token"]
    environment:
      BAO_DEV_ROOT_TOKEN_ID: dev-only-root-token   # fake, dev only; the docs say it must not start with s.
      BAO_TOKEN: dev-only-root-token               # lets bao inside the container talk to the dev server
      BAO_ADDR: http://127.0.0.1:8200              # dev mode has no TLS
```

### 2. setup-ca.sh
```
#!/usr/bin/env bash
# Builds a test CA on the throwaway dev server: a root, an intermediate, the links, a safe role, auto-tidy and the issue-only policy.
# Run it from the bao-pki-dev folder, which holds compose.yml and cert-issuer-policy.hcl. Test only, fake values only.
# Not run for the video. To run it again, start fresh: docker compose down, and delete root.pem, pki_int.csr and intermediate.pem.
set -euo pipefail
[ -f cert-issuer-policy.hcl ] || { echo "cert-issuer-policy.hcl is missing: put it in this folder first." >&2; exit 1; }
[ ! -e root.pem ] || { echo "root.pem exists: already set up. Start fresh: docker compose down, then delete root.pem, pki_int.csr and intermediate.pem." >&2; exit 1; }
trap 'rm -f root.pem pki_int.csr intermediate.pem; echo "Stopped with an error; files removed. Start fresh with: docker compose down" >&2' ERR
bao() { docker compose exec -T openbao-dev bao "$@"; }

docker compose up -d
for i in $(seq 1 30); do bao status >/dev/null 2>&1 && break; sleep 1; done
bao status >/dev/null

# 1. The root CA at pki/, ten years. Test only: the docs recommend keeping a real root outside OpenBao.
bao secrets enable pki
bao secrets tune -max-lease-ttl=87600h pki
bao write -field=certificate pki/root/generate/internal \
  common_name="Example Test Root CA" ttl=87600h > root.pem

# 2. The two links, set before the root signs anything.
bao write pki/config/urls \
  issuing_certificates="http://127.0.0.1:8200/v1/pki/ca" \
  crl_distribution_points="http://127.0.0.1:8200/v1/pki/crl"

# 3. The intermediate CA at pki_int/, two years. bao runs inside the container, so each step is piped (csr=- and certificate=-).
bao secrets enable -path=pki_int pki
bao secrets tune -max-lease-ttl=17520h pki_int
bao write -field=csr pki_int/intermediate/generate/internal \
  common_name="Example Test Intermediate CA" ttl=17520h > pki_int.csr
bao write -field=certificate pki/root/sign-intermediate \
  csr=- format=pem_bundle ttl=17520h < pki_int.csr > intermediate.pem
bao write pki_int/intermediate/set-signed certificate=- < intermediate.pem
bao write pki_int/config/urls \
  issuing_certificates="http://127.0.0.1:8200/v1/pki_int/ca" \
  crl_distribution_points="http://127.0.0.1:8200/v1/pki_int/crl"

# 4. The role: names under example.com only, 24 hours by default, 72 at most. Bare addresses, wildcards and localhost off.
bao write pki_int/roles/example-dot-com \
  allowed_domains="example.com" allow_subdomains=true \
  allow_ip_sans=false allow_wildcard_certificates=false allow_localhost=false \
  ttl=24h max_ttl=72h

# 5. Automatic tidy: every 12h by default, removes certificates 72h past expiry.
bao write pki_int/config/auto-tidy \
  enabled=true tidy_cert_store=true tidy_revoked_certs=true safety_buffer=72h

# 6. The policy a service gets: issue from this role, nothing else.
bao policy write cert-issuer - < cert-issuer-policy.hcl
echo "Test CA ready. Next: ./issue-cert.sh app.example.com"
```

### 3. cert-issuer-policy.hcl
```
path "pki_int/issue/example-dot-com" {
  capabilities = ["update"]
}

# Issue from one role and nothing else: no revoke, no tidy, no root paths.
# Issuing is a write, which OpenBao policies check as the update capability.
```

### 4. issue-cert.sh
```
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
```

### 5. revoke-and-check.sh
```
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
```

### 6. pki-checklist.md
```
# OpenBao PKI: run your own test CA, checklist (facts checked 2026-12-01)

To keep a copy: paste this into a plain text editor and save it with a name ending in .md.

## The words
- [ ] Certificate: how a server proves its name. Certificate authority (CA): whoever signs it.
- [ ] PKI: public key infrastructure, OpenBao's certificate engine.
- [ ] Root: the CA every client trusts. Intermediate: signed by the root, does the daily work.
- [ ] CSR: certificate signing request, a form asking a CA to sign.
- [ ] CRL: certificate revocation list, the signed list of cancelled certificates.
- [ ] Role: a named recipe for which names, how long and what key.

## 1. The test server
- [ ] Docker, a terminal and jq installed. A new folder, bao-pki-dev, with compose.yml.
- [ ] docker compose up -d. Dev mode: unsealed, in memory, no TLS, testing only.
- [ ] Shortcut, so you can type bao on its own: alias bao='docker compose exec openbao-dev bao'

## 2. The root and its links
- [ ] bao secrets enable pki, then raise the limit: 87600h (10 years).
- [ ] Generate the root inside OpenBao (test only). For anything real: keep the root outside OpenBao.
- [ ] Set pki/config/urls before the root signs anything (the engine can't know where it's running).

## 3. The intermediate
- [ ] Never issue straight from the root.
- [ ] pki_int with a 17520h (2 year) limit, no longer than the root's.
- [ ] CSR, signed by the root, set back. With bao inside the container, pipe the files: csr=- and certificate=-
- [ ] pki_int/config/urls for the intermediate's own links.

## 4. The role and the policy
- [ ] allowed_domains = your test domain only, allow_subdomains only if you need it.
- [ ] allow_ip_sans=false, allow_wildcard_certificates=false, allow_localhost=false (the first two default to true).
- [ ] ttl and max_ttl set (this video: 24h and 72h).
- [ ] Services get cert-issuer-policy.hcl only: update on pki_int/issue/ROLE. No revoke, no tidy, no root.

## 5. Issue
- [ ] ./issue-cert.sh app.example.com. Keep the serial it prints.
- [ ] The private key comes back once: OpenBao doesn't store it. Lost it? Issue a new certificate.
- [ ] A name outside the role, or a wildcard: refused.

## 6. Revoke and tidy
- [ ] ./revoke-and-check.sh SERIAL. Revoking by serial is privileged: keep it out of services' policies.
- [ ] Auto-tidy on: every 12h by default, safety_buffer 72h.
- [ ] For anything real: CRL auto-rebuild (/config/crl) and auto-tidy both on, as the considerations page says.
- [ ] Renewal: OpenBao's ACME server works with ACME clients such as cert-manager; it caps certificates at 90 days.
- [ ] Stuck? bao path-help pki, or bao path-help pki_int/roles/example-dot-com
- [ ] Done testing? docker compose down (everything is in memory, so it's gone).

Sources: openbao.org/docs/secrets/pki ; openbao.org/docs/secrets/pki/setup ; openbao.org/docs/secrets/pki/quick-start-root-ca ; openbao.org/docs/secrets/pki/quick-start-intermediate-ca ; openbao.org/docs/secrets/pki/considerations ; openbao.org/docs/secrets/pki/rotation-primitives ; openbao.org/docs/api/secret/pki ; openbao.org/docs/commands/write
```
