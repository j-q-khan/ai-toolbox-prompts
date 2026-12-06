path "transit/encrypt/orders-app" {
  capabilities = ["update"]
}
path "transit/decrypt/orders-app" {
  capabilities = ["update"]
}

# The app may encrypt and decrypt with its own key, and nothing else: no rotate, no export, no delete.
# Only update, never create: with create on the encrypt path, a typo in the key name would quietly make a new key.
