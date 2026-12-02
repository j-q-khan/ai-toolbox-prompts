# The app may ask for logins from the myapp role, and nothing else.
path "database/creds/myapp" {
  capabilities = ["read"]
}
