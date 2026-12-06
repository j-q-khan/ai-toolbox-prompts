# OpenBao transit, encryption as a service: checklist (facts checked 2026-12-01)

To keep a copy: paste this into a plain text editor and save it with a name ending in .md.

## The words
- [ ] Encryption as a service: OpenBao encrypts and decrypts for your app; your app never holds the key.
- [ ] Ciphertext: the scrambled data. Your app stores it; OpenBao "does not store any of this data".
- [ ] base64: any data written as plain letters and numbers. Packing, not encryption: anyone can turn it back.
- [ ] Key version: v1, v2… The ciphertext's prefix says which one locked it (vault:v1:…).
- [ ] Rotate: make a new key version. Rewrap: lock old ciphertext again with the newest version, without showing the plaintext.
- [ ] min_decryption_version: ciphertext older than this stops opening.
- [ ] Data key: a fresh key OpenBao hands you as plaintext and locked by your transit key, for files too big to send.

## 1. The test setup
- [ ] A folder of its own (bao-transit-dev) with compose.yml, both policy files and the three scripts. Dev server only.
- [ ] Shortcut, so you can type bao on its own: alias bao='docker compose exec openbao-dev bao'
- [ ] PowerShell instead: function bao { docker compose exec openbao-dev bao @args }
- [ ] bash transit-setup.sh (starts the server, enables transit, makes orders-app, loads both policies, writes ciphertexts.txt)

## 2. Encrypt and decrypt
- [ ] A short app token: export APP_TOKEN=$(docker compose exec -T openbao-dev bao token create -policy=orders-app -no-default-policy -ttl=30m -field=token)
- [ ] printf 'customer-1@example.com' | bash transit-helper.sh encrypt
- [ ] head -n 1 ciphertexts.txt | bash transit-helper.sh decrypt
- [ ] The app policy has update only, never create (create would make a new key on a typo).
- [ ] Test values only at the prompt: a real app sends data through OpenBao's API, not your shell.
- [ ] Never paste base64 into an online decoder.

## 3. Rotate
- [ ] Rotate: bao write -f transit/keys/orders-app/rotate (rotate-rewrap.sh runs it for you; new data uses the new version; old data still opens)
- [ ] Look at the key: bao read transit/keys/orders-app (version times, never the keys; latest_version; min_decryption_version)
- [ ] auto_rotate_period: at least 1h; 0 turns it off. This setup: 720h (30 days).
- [ ] AES-GCM keys: rotate before about 2^32 (4 billion) encryptions per version. Docs' example: 40 million a day, every 3 months.
- [ ] Leave exportable off: once set, it "cannot be disabled".

## 4. Rewrap and retire
- [ ] bash rotate-rewrap.sh ciphertexts.txt (rotate, rewrap into a new file, check and print every line, then raise min_decryption_version and show the old line turned away)
- [ ] The script won't overwrite an earlier ciphertexts.rewrapped.txt: after a retire it may be your only copy that opens, so move it first.
- [ ] Rewrap every copy you still need, backups included, before raising min_decryption_version.
- [ ] In an emergency, min_decryption_version can be moved back, as long as the old versions still exist.
- [ ] Old copies are then turned away: "ciphertext or signature version is disallowed by policy (too old)".

## 5. Before anything real
- [ ] Never the dev server: it keeps everything in memory and has no TLS.
- [ ] A real OpenBao server (like the Part 2 setup), with TLS.
- [ ] Requests are capped at 32MB (max_request_size); use a data key for big files.
- [ ] Every setting a path takes: bao path-help transit/keys/orders-app/config
- [ ] Done testing? docker compose down (the dev server's data is gone).

Sources: openbao.org/docs/secrets/transit ; openbao.org/docs/api/secret/transit ; openbao.org/docs/concepts/policies ; openbao.org/docs/commands/write ; openbao.org/docs/commands/path-help ; openbao.org/docs/configuration/listener/tcp ; openbao.org/docs/concepts/dev-server
