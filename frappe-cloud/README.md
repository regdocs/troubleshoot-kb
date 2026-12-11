---
title: "Frappe Cloud"
slug: "frappe-cloud"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-01"
period_end: "2026-12-11"
ticket_count: 10109
summary: "Frappe Cloud is the hosting service run by Frappe. Customers host Frappe and ERPNext sites on it. A customer groups apps into a bench, deploys the bench, creates sites on it, and then updates, backs up, restores or moves those sites. Most support tickets are about failed deploys, failed updates, sit"
---

# Frappe Cloud

Frappe Cloud is the hosting service run by Frappe. Customers host Frappe and ERPNext sites on it. A customer groups apps into a bench, deploys the bench, creates sites on it, and then updates, backs up, restores or moves those sites. Most support tickets are about failed deploys, failed updates, sites that are down, and failed restores.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Ticket count: 10,109 (from the digest).
- Busiest months: May (1,062), September (995) and November (966).

Breakdown by ticket type (approximate): To Validate 2,661 (a triage label, not a real type); Deploy issues 1,709; Bug 1,185; Site Down 793; no type 521; Site Related 497; Performance 341; Version Upgrade 267; Service Request 194; Server Down 183; Functional Query 176; Customization 140; Feature Request 115; FC Storage 87. Billing and subscription types total about 636 (hand-off only). Every other type has under 100.

Notes on the counts:

- Cluster counts are rough keyword matches on the subject and excerpt. One ticket can match two clusters.
- Digest excerpts are short, so some fixes are Unknown.
- Fix labels: "Verified" means an agent reply says the fix worked. "Suggested" means the agent suggested it and no reply confirmed it.

## Common problems

### Site update or migration fails or hangs

Rough volume: about 1,700 keyword matches. Peaks in May and September.

Symptoms: The update or migrate job runs for hours or fails. The job log shows a traceback or a SQL error. The site may show Broken or "Update Site Migrate" for a long time. Typical messages: "Waiting for table metadata lock", "Lock wait timeout exceeded", a gzip error during migrate, or "site has encountered a fatal error during last update".

Likely cause: A patch runs a long or blocking database change. An ALTER TABLE waits for old queries that still hold a lock on the table. Other causes: a patch in an app fails, an app does not match the new version, the server stalled during the update, or the update runs on very large tables.

Fix or steps:

- Open the site's Jobs page and read the first error line of the failed step.
- If the job is stuck and its log has not moved for a long time, ask support to check it. Support can clear blocking queries. (Suggested, #71160.)
- If a long patch works on large log tables (for example Version rows), purge old rows and optimise the table, then retry. (Verified, #70645: the customer ran the purge and the site worked.)
- If a patch fails because of an app bug, the app developer must fix the app and the bench must be redeployed. Retry once, not several times. (Suggested.)
- After a long migration, check that the site loads. (Verified, #72802: the migration finished after about 30 minutes and the site came back.)
- If site_not_found appears after a migration to another bench or cluster, check the domain settings. Status Unknown (#69492, #72519).

Escalate when: a production update is stuck for more than about an hour with no log progress. Escalate when the site is Broken after an update, or when a step needs support to clear locks or change the database. Escalate when there is a risk of data loss.

### Site down or unreachable

Rough volume: about 1,060 keyword matches. Peaks in April and May.

Symptoms: Error 500 ("There was an error building this page"), 502 Bad Gateway, 504 Gateway Timeout, a login page that loads forever, a site_not_found page, or a site that shows Broken or Inactive on the dashboard.

Likely cause: A broken update or app change (a traceback right after an update). A platform incident (proxy certificate renewal, container registry errors, build network problems). A database connection drop. A full server disk. A daily compute limit (see its own section). A slow external API that makes requests time out with 504.

Fix or steps:

- Check the dashboard status, then the status page for a platform incident. Many cases were platform-wide. (Verified, #82604: "the site is now back".)
- If the site broke right after an update or deploy, read the traceback and note the time of the last update. Do not retry the update until a person has checked the logs.
- For a 504 caused by a slow external API, point the user to the Frappe Cloud doc on 504 gateway timeouts: https://docs.frappe.io/cloud/site/common-issues/site-slow-504-gateway-timeout (Suggested, #73606).
- For a certificate or proxy problem across many sites, wait for the platform fix. Support posts a root-cause analysis later (#73717).

Escalate when: any production site is down for more than about 15 minutes, when many sites are down at once, or when the site is down after an update and the traceback does not show the cause.

### Restore or backup fails

Rough volume: about 950 keyword matches. Peaks in September to November.

Symptoms: A restore job fails. The restored site says an app is not installed (for example "erpnext is not installed"). A backup job fails with an error such as IsADirectoryError. Backups have not run for days. A restore fails with "public files size exceeds the 5 GB limit". After a disk cleanup, the site shows Recovering.

Likely cause: A platform bug stopped backups for a period (fixed by the platform, #74844, #76070). The restore target does not have the same apps as the backup. Two apps define the same doctype name, which blocks the restore (#81606). The public files are over the limit. A restore runs on a server that is short of disk space.

Fix or steps:

- Before a restore, take a fresh backup of the current site. (Suggested, also recommended in #81606.)
- If the target site lacks apps the backup needs, reset the site, install the same apps, then restore. (Suggested, #74819.)
- If a doctype name clash blocks the restore, fix the duplicate in the app and restore again. (Verified, #81606: the restore completed after the cause was fixed.)
- If the site shows Recovering after a disk cleanup, support can finish the job. Then click "Restore tables" on the site. (Verified, #84335.)
- If a decryption error appears after a database move, download the encryption key from the source site's Backups page and use it on the target. (Suggested, #76888.)

Escalate when: any restore on a production site, any restore that leaves a site Broken, or any request for data from before the backup window, for point-in-time recovery, or for a deleted site. These are data recovery requests and go to a person.

### Deploy fails or stays in Deploying

Rough volume: about 660 stuck-state matches and about 220 build-failure matches. These overlap. Peaks in May and September.

Symptoms: The deploy fails at a step such as "Clone Repositories", "Install Apps", "Run Validations - Pre-build", or "Upload - Docker Image". Some fail with "Image build failed" and no output. The bench stays in Deploying, Pending, Preparing or Retrying for hours. The log may show "no space left on device".

Likely cause: The build server ran out of disk space (several cases in June, September and December). Build servers were overloaded. The container registry returned errors during an image push. Builds were suspended, so deploys queued and ran late. An app has a missing dependency or does not build. A git host had a network problem.

Fix or steps:

- Open the bench group's deploy page and find the first error line. If it says "no space left on device", or the step fails with no output at pre-build or upload, it is a platform problem. Ask support, then retry a fresh deploy. (Suggested. Several agent replies said a new deploy should work now.)
- If the deploy shows Deploying after the user pressed Fail Build, support can mark it failed from the backend. Then start a new deploy. (Suggested, #78076, #78123.)
- Do not re-run many queued deploys at once. Queued deploys can update the sites later. In one incident support failed the queued deploys and asked the customer to re-run them. (Verified in that incident, #74262.)
- If the build fails on an app step, read the app's build output and fix the app: check its dependencies, lock file and Node or Python version. Then redeploy. (Suggested.)

Escalate when: a deploy stays in progress for more than about an hour with no step change, when more than one bench is stuck at the same time (a platform problem), or when a deploy would update a production site.

### Email not sent

Rough volume: about 545 keyword matches. Peak in June.

Symptoms: Emails stay in the Email Queue with status Not Sent and retry 0. They send only when someone presses Send Now. Outbound SMTP times out. A third-party relay returns "Please authenticate first" (502). The same email seems to arrive twice.

Likely cause: The scheduler stops after a long time with no login to the site. Frappe does this on purpose. In one case the platform had paused sending. In one case outbound port 587 was blocked. A relay needs an extra site config setting. Duplicates are often copies in the sender's Sent folder, not second sends.

Fix or steps:

- Check the Email Queue and the scheduler. If nobody has logged in for some time, log in as a user with access and confirm the scheduler runs. (Suggested, #75597.)
- If the platform paused sending, support can resume it. (Verified, #69222: sending resumed and emails went out.)
- For a relay that rejects the login, support can add the site config setting the relay needs. (Suggested, #77215.)
- For duplicates, compare the Email Queue entries with the Sent folder. One queue entry sent to several people shows up once per recipient in the sender's Sent folder. (Agent explanation, #80373.)

Escalate when: the queue stays stuck after a login, when outbound ports are blocked for more than one site, or when there is a platform-wide email outage.

### Login, 2FA or SSH access

Rough volume: about 530 keyword matches. Peak in October.

Symptoms: Cannot log in as the admin user. Non-admin users see "User None does not have doctype access via role permission". The user lost the 2FA authenticator. SSH fails with "Too many authentication failures" or "Certificate invalid". The SSH option is missing for a new team.

Likely cause: A creation-failed flag on the site blocks admin login. A role permission problem blocks non-admin users. The user has three or more SSH keys loaded, so the SSH server gives up. A new team waits 7 days before SSH certificates are issued. The SSH gateway's host certificate can expire.

Fix or steps:

- Admin login after a failed site creation: support clears the creation-failed flag. (Suggested, #83101.)
- Non-admin users who cannot access a doctype: check the user's roles and permissions in the site. (Verified, #72499: the agent fixed a permission issue and closed the ticket as resolved.)
- SSH "Too many authentication failures": limit the keys offered to the gateway, for example with an SSH config that sets IdentitiesOnly and one key file. (Suggested, #60408.)
- New team and SSH: the 7-day wait is by design. Tell the user to wait, then ask again. (Suggested, #64244.)
- Lost 2FA: support can disable 2FA only after an identity check. (Done in ticket #68368.) The identity check is a hand-off.

Escalate when: any account access request, any 2FA reset, any change of admin email, or any team or ownership transfer. These go to a person. Escalate also when the SSH gateway certificate fails.

### Version upgrade blocked or fails

Rough volume: about 270 typed tickets, more by keyword. Peak in January.

Symptoms: The upgrade button is inactive. The message says the site "already has a pending or ongoing version upgrade". The upgrade is blocked because some apps are missing. The upgrade stops at a step. After the upgrade an app stops working.

Likely cause: The target bench group (the v16 group) does not have every app the site uses. An app has no v16 branch or is not compatible with v16. A pending upgrade is already queued. A patch fails during the migration.

Fix or steps:

- Compare the apps on the site with the apps in the target bench group. Add every app to the target group, on the branch for the new version. (Suggested, #57607, #57323.)
- Check each app for v16 compatibility. If an app is not compatible, its developer must update it. (Suggested, #69991.)
- Test the upgrade on a clone of the site first. (Suggested.)
- A v15 to v16 upgrade that failed on the platform side was resolved by support. (Verified, #70430.)
- A "pending or ongoing" block was reported in November. Status Unknown (#83566).

Escalate when: the upgrade fails at the migration step, when the site is in production, or when the blocker is a pending upgrade the user cannot see.

### Custom app or app install fails

Rough volume: about 520 keyword matches. Peak in July.

Symptoms: The "Install Apps" step fails. The asset build fails with a missing module. An app installs on the bench, but the site does not change. An uninstall stays pending for a long time. An API key call returns "Function is not whitelisted".

Likely cause: The app's package file is missing a dependency (for example a React module). The app does not match the Frappe version. The git host did not respond in time. The app is on the bench, but the site still runs the old bench. An app is still installed on a site, so the site cannot move to a bench without it.

Fix or steps:

- Read the build output for the first missing module or failed command.
- Fix the app: add the missing dependency, pin versions, and check that the branch matches the Frappe version. Push, then redeploy the bench. (Suggested, #63288: the agent said the developer must add the dependency and redeploy.)
- After the bench is deployed, update the site to the new bench. A deploy alone does not change the site. (Suggested, #79696.)
- To remove an app from a site, use the site's Apps page. (Suggested, #67236, #78803.)

Escalate when: the build fails for every app, or when git host access fails for several benches.

### Slow site, lock wait or deadlock

Rough volume: about 450 keyword matches. Peak in July.

Symptoms: Pages time out. The error log shows "Lock wait timeout exceeded (1205)" or "Deadlock Occurred", often on the naming series table during payments or invoices. The site is slow around midnight. Background jobs queue up.

Likely cause: Two or more transactions wait for the same row lock. This is usually in app code. MariaDB stops a query after 50 seconds. Too many background workers write to the same series table at once. The database server is short of memory and does heavy I/O at busy times.

Fix or steps:

- Check the error log for 1205 or 1213. Note the table and the time.
- Reduce the number of background workers if they all write to the same series table. (Suggested, #72811.)
- If an app holds a lock too long, the app developer must fix the code. (Cause stated by the agent, #76576.)
- If the database server is short of memory, ask support to upgrade it. (Agent says fixed, #72303.)
- Recurring midnight slowdowns need a platform review. Status Open (#59380).

Escalate when: slowdowns repeat at the same time each day, when the database server is short of memory or I/O, or when many users are affected.

### Database or server disk full

Rough volume: about 400 keyword matches. Peak in November.

Symptoms: The dashboard shows database usage over the plan limit. Builds, migrates or restores fail with "no space left on device". The site shows Broken or Recovering. A server storage alert fires.

Likely cause: The site database is over its plan limit (one case was 783 MB used against a 500 MB limit). Version and log tables grow fast. Many restores or backups fill the server disk. A build server or the database server disk is full.

Fix or steps:

- Find the largest tables with the Database Analyzer on the dashboard. (Suggested, #57098.)
- Purge old Version and log rows, then optimise the tables. (Verified, #70645: the customer ran the purge.)
- For a plan limit, add storage on a server type that supports add-on storage, or change the plan. Add-on storage is not available on every server type (#78635). A paid change is a billing hand-off.
- For a full server disk, support can move the site to another server in the same region. This needs some downtime. (Suggested, #84669.)

Escalate when: any server disk is full, any move between servers, or any paid storage change.

### Domain or SSL

Rough volume: about 360 keyword matches. Peak in October.

Symptoms: A custom domain stays Pending. A new domain shows Not Found. An SSL error appears. The domain still points to the old server after a move.

Likely cause: The DNS record is an A record that points to the old proxy. A CNAME record is the supported choice. The new domain is not set as the primary domain. A platform incident affected certificate renewal.

Fix or steps:

- Check the DNS record type. Use a CNAME to the host shown on the site's Domains page, not an A record. (Suggested, #62179.)
- If the site opens at the old domain, make the original domain the primary and remove the new one. (Verified, #57649: the ticket was marked Resolved.)
- If a domain stays Pending after DNS is correct, ask support to re-check. (Verified, #58809: support re-checked and the domain became active.)
- For SSL errors across many sites, wait for the platform fix. (Suggested, #73717.)

Escalate when: DNS is correct for more than a day and the domain is still Pending, or when SSL fails on many sites.

### Scheduler or background workers stopped

Rough volume: about 140 keyword matches. Peak in November.

Symptoms: Scheduled jobs do not run. Jobs stay Queued. The log says there is no RQ worker. The site log shows a Redis queue error.

Likely cause: The scheduler stops after a long time with no login. The server disk filled up and stopped the workers. The queue configuration file was damaged when the disk filled.

Fix or steps:

- Check that the scheduler is enabled in the site config, and check the last login date. (Suggested, #75597.)
- If the cause is a full disk, ask support. Do not retry a restore or bench update until the disk is fixed. (Cause confirmed by the agent, #84638.)
- If the queue configuration is damaged, support repairs it. Then rebuild or update the bench. (Cause confirmed by the agent, #83221.)

Escalate when: workers stop with no disk or login cause, or when the server disk is full.

### Daily compute limit reached

Rough volume: about 95 keyword matches. Peak in November.

Symptoms: The site shows "Daily usage limit reached. This site has used up the compute time." The site is suspended until the daily reset.

Likely cause: The site used more CPU time in a day than its plan allows. Common causes are background jobs of installed apps (for example an integration queue) and slow external API calls.

Fix or steps:

- Check the site's jobs and logs for the day. Find the job or app that used the most compute, then stop or fix it. (Verified in #81525: the agent listed the largest users.)
- If the workload needs more compute, the customer needs a larger plan. A plan change is a billing hand-off.
- Manual resets are no longer offered. Do not promise a reset. (Known limit, #82254.)

Escalate when: the user asks for a limit reset or a plan change (both go to a person), or when the spike has no clear job behind it.

### Site creation stuck or broken

Rough volume: about 85 keyword matches. Peak in April.

Symptoms: The site shows Broken or "Site creation failed". The site stays Pending for hours or days. The user cannot drop the site because it is still pending.

Likely cause: A server problem during creation. A database step was blocked. The creation-failed flag stayed set. The server had no free disk space.

Fix or steps:

- If the site is Broken, drop it and create a new one, or restore it from a backup. (Suggested, #76242.)
- If the site is stuck in Pending and cannot be dropped, support must clear the job. (Suggested, #83308.)

Escalate when: a site stays Pending for more than about 1 to 2 hours, or when the user cannot drop the site.

## Known bugs and limits

Fixed (an agent reply confirmed the fix):

- Build servers ran out of disk space during deploys. Each incident was fixed by the platform. The same problem came back in December (#70535, #84650).
- Database user creation failed for large sites. Fixed (#81036).
- An automatic site update broke a site because of a bug in an app. The bug was fixed and the site was updated by hand (#71430).

Open:

- SSH gateway host certificate expired (#84398).
- Lock waits on series tables under heavy concurrent workers (#72811).
- No compute alerts at 50% and 80% of the daily limit (#83268).

By design:

- Point-in-time recovery for databases is not available. The recovery point objective is up to 24 hours (#77006).
- Granular role permissions for "dangerous actions" on a site are not in the current version. Wait for the next version (#82366).
- On-prem replication and failover work only with separate app and database servers, not unified servers (#64838).

## Hand off to a person

The assistant must not handle these alone. Tell the user that a support person will reply.

- Billing and refunds: invoices, payment methods, failed payments, credits, plan changes, downgrades, paid storage add-ons, and server charges.
- Account access: 2FA resets, lost authenticators, admin lockouts that need an identity check, admin email changes, and team or ownership transfers.
- Data recovery: restores of production sites, restores of dropped or deleted sites, requests for data older than the backup window, point-in-time requests, and binary log requests.
- Security reports, vulnerability questions, data privacy and compliance (data processing agreements, disaster recovery reports, residency evidence).
- Feature requests: granular roles, compute alerts, backup toggles, on-prem failover, and new server types.
- Server actions: server moves, server purchases, bulk deletes, and any plan change on a production site.
- Compute limit resets, which support decides case by case.
- Any problem that still fails after two retries with no clear log line.

## Ask the user first

Collect these facts before answering. Do not repeat a site name, server name or customer detail back in the reply.

- The Frappe or ERPNext version of the site and the bench (for example v15 or v16).
- The plan, the server type (shared, dedicated, unified or on-prem), and whether the site is production, staging or test.
- The exact error text, where it shows, and which step failed (if it is a deploy or a job).
- What changed in the last 24 hours: update, deploy, app install, restore, migration, plan change, or domain change.
- When the problem started, with the time zone.
- The custom apps in use, and whether their repo is private.
- The last login date (email or scheduler questions), or database and storage usage (limit or disk questions).
- The domain type (A record or CNAME) and the domain status, if the question is about a domain.
- Whether the user has retried, and what happened.
