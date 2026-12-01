# Sources: OpenBao Unseal and KV Secrets Explained: Unseal Keys, Auto Unseal and Your First Secret

Part 3 of the OpenBao series.

- OpenBao latest release, v2.7.3, published 2026-11-19, not a pre-release (GitHub API, fetched 2026-12-01): https://github.com/openbao/openbao/releases/tag/v2.7.3
- OpenBao docs, Seal/Unseal (fetched 2026-12-01): https://openbao.org/docs/concepts/seal/
- OpenBao docs, Architecture (fetched 2026-12-01): https://openbao.org/docs/internals/architecture/
- OpenBao docs, operator init (fetched 2026-12-01): https://openbao.org/docs/commands/operator/init/
- OpenBao docs, operator unseal (fetched 2026-12-01): https://openbao.org/docs/commands/operator/unseal/
- OpenBao docs, operator seal (fetched 2026-12-01): https://openbao.org/docs/commands/operator/seal/
- OpenBao docs, status (fetched 2026-12-01): https://openbao.org/docs/commands/status/
- OpenBao CLI source, status output format at v2.7.3 (fetched 2026-12-01): https://github.com/openbao/openbao/blob/v2.7.3/internal/command/format.go
- OpenBao docs, Tokens, Root tokens (fetched 2026-12-01): https://openbao.org/docs/concepts/tokens/
- OpenBao docs, seal stanza overview (fetched 2026-12-01): https://openbao.org/docs/configuration/seal/
- OpenBao docs, seal pages, each page's header (fetched 2026-12-01): https://openbao.org/docs/configuration/seal/transit/
- OpenBao docs, Dev server (fetched 2026-12-01): https://openbao.org/docs/concepts/dev-server/
- OpenBao docs, server command, dev options (fetched 2026-12-01): https://openbao.org/docs/commands/server/
- OpenBao docs, KV secrets engine version 2 (fetched 2026-12-01): https://openbao.org/docs/secrets/kv/kv-v2/
- OpenBao docs, secrets enable (fetched 2026-12-01): https://openbao.org/docs/commands/secrets/enable/
- OpenBao docs, kv put (fetched 2026-12-01): https://openbao.org/docs/commands/kv/put/
- OpenBao docs, kv patch (fetched 2026-12-01): https://openbao.org/docs/commands/kv/patch/
- OpenBao docs, kv get (fetched 2026-12-01): https://openbao.org/docs/commands/kv/get/
- OpenBao docs, kv destroy (fetched 2026-12-01): https://openbao.org/docs/commands/kv/destroy/
- OpenBao docs, kv undelete (fetched 2026-12-01): https://openbao.org/docs/commands/kv/undelete/
- OpenBao docs, kv metadata (fetched 2026-12-01): https://openbao.org/docs/commands/kv/metadata/
- OpenBao docs, KV version 2 API (fetched 2026-12-01): https://openbao.org/docs/api/secret/kv/kv-v2/
- OpenBao Dockerfile at v2.7.3 (fetched 2026-12-01): https://github.com/openbao/openbao/blob/v2.7.3/Dockerfile
- Docker Hub, the openbao/openbao 2.7.3 tag (fetched 2026-12-01): https://hub.docker.com/r/openbao/openbao/tags
- Linked videos (public on 2026-12-01): https://youtu.be/Nar0hptXoYw

## Images

- openbao-auto-unseal.png: https://raw.githubusercontent.com/openbao/openbao/main/website/public/img/openbao-auto-unseal.png (MPL-2.0, openbao/openbao)
- openbao-shamir-seal.png: https://raw.githubusercontent.com/openbao/openbao/main/website/public/img/openbao-shamir-seal.png (MPL-2.0, openbao/openbao)
- layers.png: https://raw.githubusercontent.com/openbao/openbao/main/website/public/img/layers.png (MPL-2.0, openbao/openbao)
