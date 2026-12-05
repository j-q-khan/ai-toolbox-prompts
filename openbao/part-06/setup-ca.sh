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
