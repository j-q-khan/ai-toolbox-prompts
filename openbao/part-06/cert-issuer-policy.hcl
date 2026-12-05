path "pki_int/issue/example-dot-com" {
  capabilities = ["update"]
}

# Issue from one role and nothing else: no revoke, no tidy, no root paths.
# Issuing is a write, which OpenBao policies check as the update capability.
