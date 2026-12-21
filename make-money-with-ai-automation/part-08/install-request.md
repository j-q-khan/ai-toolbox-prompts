# Install request: try n8n or Nextcloud in a test folder (paste into Claude Code)

Made-up clients only. Claude Code shows each command and waits for your OK.

I want to try one of these tools for a made-up accounting firm only: n8n (https://github.com/n8n-io/n8n), workflow automation under the Sustainable Use License, which is fair-code, not open source; or Nextcloud (https://github.com/nextcloud/server), file sharing on your own server, AGPL-3.0 licence. Ask me which one first. Then fetch that tool's README and install docs today and tell me in plain words what my computer needs and whether I already have it (Docker for both); if I don't, give me the official link and stop until I say it's installed. Work only inside a new folder named test- followed by the tool's name, like test-n8n, that you create in the place I name. Show me each command before you run it and wait for my OK. Never pipe a downloaded script into a shell: download any install script first, show it to me, then run it only if I say so.

First, in every case: save sample-checklist.md and reminder-wording.md from this folder into the test folder, and split sample-checklist.md into the two made-up CSV files it shows (checklist.csv, reminder-log.csv).

For n8n: use the Docker route in its README with a named volume, and publish port 5678 to 127.0.0.1 only, so nothing is open to my network. Build the steps in workflow-outline.md: a Schedule Trigger on a weekly interval, Read/Write Files from Disk on a folder n8n may use (from n8n 2.0 that's ~/.n8n-files by default; keep it that way), Extract From File for the CSV, a filter for forms not yet received, grouping by client, and the wording level from reminder-log.csv. Leave the e-mail step as a placeholder that shows each draft on screen unless I give you a test mailbox of my own, and then only create drafts, never send. There is no AI step in the running workflow.

For Nextcloud: use the test route its install docs give today (Docker if they offer one), on this computer only, with its port published to 127.0.0.1. Create a folder per made-up client, share each as a File drop with Password protect and an expiration date, and show me where those options are. Upload a made-up text file through one link to show that the link can add files but not see them.

Paperless-ngx (https://github.com/paperless-ngx/paperless-ngx, GPL-3.0) only if I ask, and only with made-up documents: its README says files are stored without encryption. Never connect it to n8n or any AI tool.

Never use a real firm, a real client, a real name or e-mail, a real tax form or document, or any real mailbox or portal at any step, and never send any client detail to an AI tool. When it's running, tell me how to open it and the first three things to try. Then tell me how to stop it, remove every container and volume, and delete the test folder.
