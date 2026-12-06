path "transit/rewrap/orders-app" {
  capabilities = ["update"]
}

# A rewrap job may move old ciphertext to the newest key version, and nothing else.
# Rewrap never returns plaintext, so this job never sees the data.
