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
