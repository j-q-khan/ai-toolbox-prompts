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
