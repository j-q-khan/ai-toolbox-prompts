# Full code: OpenBao vs Infisical: Which Secrets Manager Should You Use?

The files from this video: a decision checklist and a cost script, written from each project's own pages (checked 2026-12-01). The script does arithmetic only; it connects to nothing. Not run for the video.

### 1. secrets-manager-checklist.md
```
# OpenBao vs Infisical: decision checklist (facts checked 2026-12-01)

To keep a copy: paste this into a plain text editor and save it with a name ending in .md.
Prices and plans change. Check infisical.com/pricing and openbao.org on the day you decide.

## The words
- [ ] Secrets manager: where apps fetch passwords and keys, with a note of who took what.
- [ ] Dynamic secret: a database login made on the spot for one app, deleted when its time runs out.
- [ ] Identity (Infisical): any human or machine that authenticates to Infisical. Every app counts.
- [ ] Sealed (OpenBao): locked after a restart until the unseal keys are entered, or auto unseal is set up.

## 1. Count your identities
- [ ] People who sign in: ___
- [ ] Apps, pipelines and servers that fetch secrets: ___
- [ ] Total identities: ___ (Infisical Free covers up to 5)

## 2. The licence
- [ ] OpenBao: MPL-2.0, the whole repo, no paid edition from the project.
- [ ] Infisical: MIT outside its ee/ folders; ee/ code needs an Infisical Enterprise License in production (free for development and testing).

## 3. What each need costs (Infisical plan / OpenBao)
- [ ] Store secrets and hand them to apps: Free / free
- [ ] Access controls and audit log retention: Pro and up / free (policies, audit devices)
- [ ] Dynamic database secrets: Advanced and up / free (database engine)
- [ ] Own certificate authority: Free allows 1 CA, 10 active certificates, no wildcards / free (PKI engine)
- [ ] Publish revocation lists (CRL) or OCSP: Enterprise certificate plan / free
- [ ] Encryption for app data: pricing table lists KMS and HSM support as Enterprise; plain encrypt and decrypt plan not stated, ask Infisical / free (transit engine)
- [ ] Namespaces, one server split per team: Vault needs an Enterprise licence / OpenBao documents them in the free server

## 4. Price (Infisical, per identity a month, checked 2026-12-01)
- [ ] Free: $0 for up to 5 identities.
- [ ] Pro: $20 billed yearly, $23 monthly.
- [ ] Advanced: $40 billed yearly, $46 monthly.
- [ ] Enterprise: priced on request. Self-hosted: most features free (Infisical's docs); paid features, contact sales.
- [ ] Upgrading charges every identity, including the first 5.
- [ ] 14-day free trial on Pro and Advanced.
- [ ] My cost: bash infisical-cost.sh MY_IDENTITY_COUNT

## 5. Who runs it
- [ ] OpenBao: I run the server, unseal it after every restart (or set up auto unseal), and turn on the web interface with ui = true.
- [ ] Infisical Cloud: Infisical runs it.
- [ ] Infisical self-hosted: PostgreSQL plus Redis (required), and the ENCRYPTION_KEY backed up.

## 6. Test before you trust it
- [ ] Restart test: does it come back, and who unseals it?
- [ ] Restore test: OpenBao unseal keys kept safe; Infisical ENCRYPTION_KEY backed up.

## 7. Decision
- [ ] On my own or a home lab: Infisical Free (up to 5 identities) or OpenBao if I enjoy running servers.
- [ ] Small team needing access controls: Infisical Pro per identity, or OpenBao plus the time to run it.
- [ ] Moving off Vault Community Edition: OpenBao's in-place migration guide.
- [ ] Developers want one screen per environment and syncs: Infisical.
- [ ] My pick: ________  Date: ________

Sources: openbao.org ; openbao.org/docs/get-started/operator-qs ; openbao.org/docs/configuration/ui ; openbao.org/docs/concepts/namespaces ; openbao.org/docs/guides/migration ; github.com/Infisical/infisical LICENSE and backend/src/ee/LICENSE.md ; infisical.com/pricing ; infisical.com/docs/documentation/platform/dynamic-secrets/overview ; infisical.com/docs/self-hosting/configuration/requirements ; infisical.com/docs/self-hosting/deployment-options/docker-compose ; developer.hashicorp.com/vault/docs/enterprise/namespaces
```

### 2. infisical-cost.sh
```
#!/usr/bin/env bash
# Works out Infisical's Secrets Management price for your identity count, from infisical.com/pricing as checked 2026-12-01.
# Arithmetic only: it connects to nothing and saves nothing. Prices change, so check the page on the day.
# An identity is any human or machine that authenticates to Infisical: count every person, app, pipeline and server.
# Usage, in a terminal in the folder where you saved it: bash infisical-cost.sh 10
set -euo pipefail
N="${1:?usage: bash infisical-cost.sh IDENTITY_COUNT, a whole number}"
case "$N" in
  ''|*[!0-9]*) echo "Give a whole number of identities, like 10." >&2; exit 1 ;;
esac
N=$((10#$N))
echo "Infisical prices, checked 2026-12-01 (infisical.com/pricing)."
echo "Identities: $N"
if [ "$N" -le 5 ]; then
  echo "Free: \$0 a month (up to 5 identities)."
else
  echo "Free: not enough, it covers up to 5 identities."
fi
echo "Pro, billed yearly: \$$((N * 20)) a month (\$$((N * 20 * 12)) a year)"
echo "Pro, billed monthly: \$$((N * 23)) a month"
echo "Advanced, billed yearly: \$$((N * 40)) a month (\$$((N * 40 * 12)) a year)"
echo "Advanced, billed monthly: \$$((N * 46)) a month"
echo "Upgrading charges every identity, including the first 5. Enterprise and self-hosted: ask Infisical's sales team."
echo "OpenBao has no paid tier from the project: the cost is your server and your time."
```
