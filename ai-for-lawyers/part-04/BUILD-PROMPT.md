# Claude build prompt: AI for Lawyers, Part 4 (facts checked 2026-12-12)

Paste this into Claude Code in a new, empty test folder. It writes a Docker Compose setup for trying Paperless-ngx on your own computer, pinned to one release from the project's own docs, reachable only from that computer, with a folder of invented documents to try it on. It installs nothing and starts nothing; you start it yourself when you're ready.

Goal: make a safe test setup for Paperless-ngx (a free, self-hosted app that turns scanned paper into a searchable archive) so I can try it with invented documents only, before my firm decides anything.
Inputs: none from me. Use only Paperless-ngx's own docs and its docker/compose folder on GitHub (https://github.com/paperless-ngx/paperless-ngx/tree/main/docker/compose), and no real client, person or matter.
Steps, in order:
1. Check the folder is empty apart from this conversation's files. If docker-compose.yml, docker-compose.env, README.txt or a folder called consume or export already exists, stop and tell me.
2. Write docker-compose.yml based on the project's SQLite example: a broker service and a webserver service. Pin the webserver image to the release tag 3.6.0 (ghcr.io/paperless-ngx/paperless-ngx:3.6.0), never latest, and pin the broker image to the exact tag the project's example uses.
3. Publish the web port only on this computer: 127.0.0.1:8000:8000, so nothing is open to the internet or the office network.
4. Write docker-compose.env with a long random PAPERLESS_SECRET_KEY, PAPERLESS_TIME_ZONE left as a placeholder in square brackets for me to fill in, and PAPERLESS_OCR_LANGUAGE set to eng. Put no passwords in any file; the README says how to create the admin user at the first start.
5. Create the folders consume and export, and put three invented sample documents in a folder called invented-samples: plain-text letters from an invented bakery, an invented landlord and an invented court clerk, each marked "INVENTED SAMPLE, NOT A REAL DOCUMENT" at the top.
6. Write README.txt: what Paperless-ngx is, that this is a test setup for invented documents only, how to start it with docker compose up -d, how to open it at http://127.0.0.1:8000, how to stop it with docker compose down, how to delete everything afterwards, that the image is pinned to 3.6.0 and how to check the project's release notes before changing that, and that real client files go in only after the firm has approved and secured the setup. Add "This is not legal advice."
7. Don't run docker, don't download any image, and don't install anything. I'll start it myself.
Safety: invented documents only; nothing open to the internet; one pinned release; no client files; don't overwrite any file.
Output: docker-compose.yml, docker-compose.env, README.txt, the consume, export and invented-samples folders, and a three-line note saying what you made and how to start it.
