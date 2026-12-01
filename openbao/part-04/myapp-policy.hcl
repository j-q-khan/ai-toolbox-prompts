path "secret/data/myapp/*" {
  capabilities = ["read"]
}

# View-only access to one app's secrets in the KV version 2 store at secret/.
# KV version 2 needs data/ in the path: secret/data/myapp/..., not secret/myapp/...
