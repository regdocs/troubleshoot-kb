---
title: "Frappe Framework"
slug: "frappe-framework"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-01"
period_end: "2026-12-10"
ticket_count: 1149
summary: "Frappe Framework is the base app that every Frappe product runs on. It gives the desk UI, DocTypes, permissions, print formats, background jobs, the REST API, login and two-factor auth, and the `bench` command line tool. Apps such as ERPNext and HRMS run on top of it, so many tickets mention an app "
---

# Frappe Framework

Frappe Framework is the base app that every Frappe product runs on. It gives the desk UI, DocTypes, permissions, print formats, background jobs, the REST API, login and two-factor auth, and the `bench` command line tool. Apps such as ERPNext and HRMS run on top of it, so many tickets mention an app but the cause sits in the framework. This guide covers the framework-level causes and fixes.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Tickets in the digest for this product: 1,149. Counts below are approximate, taken from the digest with keyword matching. A ticket can match more than one cluster.
- Breakdown by ticket type (from the digest): Bug 460, To Validate 243, Functional Query 76, Customization 72, Feature Request 43, Deploy issues 33, How to 26, Performance 23, Version Upgrade 19, UI/UX 19, Site Down 19, Non Replicable 17, Duplicate 14, Invalid 13, Site Related 12, no type 12, Service Request 11, Data Issue 11, Other types 26 (Unsupported Plan, Server Down, Unsupported Application, Internal, and single tickets).
- Status: about 1,020 Closed, 71 Resolved, 42 Replied, 13 Awaiting Approval, 3 Open.
- Caution: about 510 tickets (44%) end with the automated "awaiting your response" message. Many of these closed with no confirmed fix. Do not read a closed ticket as a confirmed fix.
- Peak months, by cluster: desk and workspace issues peaked in June, February and May. Upgrade and migrate issues peaked in January, October and February. Permission issues peaked in July and June. Email issues peaked in June. Timeout and background job issues peaked in March, August and September.

## Common problems

Fix status used below:
- Verified: a reply says the fix worked.
- Fixed upstream: a release has the fix, but no reply confirmed it for that ticket.
- Suggested: steps from an agent. Not confirmed.
- Unknown: no usable fix in the ticket.

### 1. Workspaces and desktop icons are missing or wrong (about 120 to 150 tickets)

- Symptoms: a new workspace or desktop icon does not show. It shows for the Administrator but not for other users. Icons disappear after an update. Opening a workspace gives an error such as "Error when opening the Build workspace" [#61395]. An icon shows "Page home not found" [#80496].
- Likely cause: the Desktop Icon, Workspace and role rows are out of sync. A workspace or icon has roles the user does not hold. A workspace set to "Standard" is locked for editing [#70216]. A workspace value that points at the wrong thing causes a 500 error on login [#58763]. A single DocType shortcut in a workspace caused a ProgrammingError in a v15 release [#61336]. A bench update or migrate can remove user-made icons or workspaces [#60588, #77301].
- Fix or steps:
  - Ask for the Frappe version and the roles the user has. Compare them with the roles on the workspace.
  - Clear the site cache, then reload the desk (Suggested) [#60607].
  - Update the framework to the latest patch. Fixes shipped for desk icons and restricted modules (Fixed upstream) [#58494, #61319, #71168].
  - To edit icons, right-click near the icons. The old Edit button was removed (Fixed upstream) [#61319].
- Escalate when: icons are missing for all users after an update. A workspace or icon was deleted by an update or migrate (data loss). A Standard workspace must be changed.

### 2. Upgrades and migrations fail (about 125 to 150 tickets)

- Symptoms: "Update Site" or "Migrate" fails. The site shows errors after a v15 to v16 upgrade. List views fail with "Field not permitted in query: __comments" [#81110]. Saving Customize Form fails with "Parent DocType is mandatory for internal links" after a v15 to v16 upgrade [#79017]. Migrate fails with a "Trim Tables" error on an old DocType [#58278].
- Likely cause: a framework bug in one release, fixed in a later patch. Database columns that no longer match the DocType definition. A site that still serves users while migrate runs, so a connection holds a lock on a core table [#82077]. Very large tables that hit a timeout during schema change [#62146, #57701]. The server runs out of memory during migrate [#59126]. The bench group is on an older framework than the site.
- Fix or steps:
  - Update the framework to the latest patch on the bench group first, then update the site (Suggested by agent) [#67825].
  - Read the traceback. Check whether it matches a patch named in a reply (for example v15.101.3, v15.111.1, v15.112.0, v16.17.3, v16.22.0) (Fixed upstream).
  - For fields left in the database but not in the DocType, open the DocType's Customize menu and use Trim Tables (Suggested) [#58278].
  - Before a restore and migrate, pause the site so no user connection holds a lock (Suggested) [#82077].
  - Rebuild Global Search before a big upgrade when tables are large (Suggested) [#57701].
  - Test the upgrade on a staging site first. A migrate that fails on test will fail on live [#58928].
- Escalate when: migrate fails with the same error after the latest patch. The server runs out of memory or the schema lock keeps coming back. Data is missing after a migrate [#77301, #74037]. The site is on a version past end of life (Version 14 is not supported) [#60995]. Anyone asks for a MariaDB upgrade (server side) [#65884, #82646, #70921].

### 3. "Not permitted" or 403 errors, and roles that change (about 95 to 125 tickets)

- Symptoms: "Not permitted" on a document, list or report. A 403 on a list view that has a Link field. Roles appear on users by themselves [#74583]. Roles or permissions disappear after a migrate [#74037]. Login gives a 500 error for non-admin users when User Permissions are on [#59866].
- Likely cause:
  - The user can read a document but cannot write to a linked document that the save also changes. A Stock Entry updated a Project field, so the user needed write access on the Project [#60401].
  - A shared document links to a doctype the user cannot read. The list view then returns 403 [#78647]. Report view had the same issue for link titles, fixed in v15.121.2 [#78766].
  - A bulk role merge left duplicate role rows. The support team cleaned them up [#63917].
  - The site runs an old framework version with an old permission bug [#74583].
- Fix or steps:
  - Check the DocType's permissions, the User Permissions, and the Link target. Check whether the user can read the Link target.
  - Check whether the user can write the linked document too.
  - Update the framework to the latest patch (Fixed upstream) [#78766, #59866].
  - Do not give the System Manager role as a quick fix. Ask for the account owner's approval first.
- Escalate when: an admin is locked out or loses System Manager access [#82407]. Roles change and no one on the team did it. Permissions must be restored from a backup [#76844].

### 4. Print formats and PDF generation fail (about 90 to 110 tickets)

- Symptoms: the PDF download fails or hangs. A blank PDF. The letterhead is missing on reports. wkhtmltopdf says "ConnectionRefusedError" [#71036]. Chrome PDF says "Chromium startup timeout" [#80937]. Images are broken in the PDF [#73482]. Print Format Builder is missing its sidebar [#58240].
- Likely cause: the PDF engine is not set up or not running on the bench (wkhtmltopdf or Chrome). Chrome is missing its shared libraries on the server [#74397]. The print format code has a Jinja error after an update [#79923]. The Print Designer app is older than the framework [#56746, #77975]. A letterhead bug in report print [#57699, #57823, #58130].
- Fix or steps:
  - Check which PDF generator the site uses in Print Settings, and the exact error text.
  - Update the framework and the Print Designer app together (Fixed upstream) [#77975].
  - Letterhead on reports: update to the release that names the fix (v15.97.0 or later) (Fixed upstream) [#58130].
  - For a Jinja print format error after an upgrade, open the print format and check the template code (Suggested) [#79923].
  - For broken images, check that every image URL in the template is reachable from the server (Unknown fix) [#73482].
- Escalate when: the PDF engine is missing or not running on a server (server side). Chrome PDF times out on every print [#80937, #80938]. wkhtmltopdf fails and the team cannot reproduce it [#71036].

### 5. Timeouts, 502 and 504 errors, and slow pages (about 90 to 160 tickets)

- Symptoms: 502 Bad Gateway or 504 Gateway Timeout. Pages stop loading. A report or export times out. The desk is slow for all users.
- Likely cause: the server is too small for the load [#59360, fixed by upgrading the server]. Too few workers for the traffic [#62030, #78815]. The Error Log table is huge, so the Error Log list times out. One case had 14.8 GB and 4.2 million rows [#68357]. A cache drop breaks the socket.io session on a shared bench [#74533]. A two-factor login 502 bug [#83387] (see cluster 8).
- Fix or steps:
  - Check whether the error hits all users or one site. A site-wide error can be a server problem [#78572].
  - Delete old Error Log records. Support deleted records older than a set date and the site recovered (Fixed upstream, manual cleanup) [#68357].
  - For a big report or PDF export, filter it to fewer rows or run it in the background (Suggested) [#77172, #76227].
  - Ask support to add workers only after a load test shows the need [#62030]. Workers are changed by support, not by the user.
- Escalate when: the site is down for all users. A 502 comes back after a cache drop. A worker count or server size change is needed.

### 6. Background jobs, the scheduler and RQ workers (about 35 to 70 tickets)

- Symptoms: a scheduled job stops in the middle [#72934]. Daily jobs do not run but the scheduler looks active [#62991]. The scheduler is inactive for weeks [#79735]. Background jobs are not queued [#65922]. A prepared report stays in "Queued" [#66256]. A Server Script `frappe.enqueue` always fails [#66517]. A Transaction Deletion Record is stuck [#77025].
- Likely cause: a background job runs past the job timeout in the RQ queue [#72934]. The scheduler is disabled on the site. The RQ worker count dropped on its own [#68414]. A very large job, such as deleting millions of rows, runs too long in the queue [#77025].
- Fix or steps:
  - Check whether the scheduler is enabled for the site. The bench command is `bench --site <site> enable-scheduler` (standard framework command, not from a ticket).
  - Split large jobs into smaller batches (Suggested) [#72934].
  - Email runs every 4 minutes by default. Changing `scheduler_interval` in site config also changes the timing of other jobs [#73392].
  - On a UAT site restored from live, set `mute_emails` to 1 in site config so no mail goes out [#71488].
  - A stuck deletion was finished by running the same logic outside the queue (Fixed, manual) [#77025].
- Escalate when: the scheduler stays off. Workers keep dropping. A large data delete must run. Any change to worker counts (support only).

### 7. Emails not sent or not received (about 80 to 95 tickets)

- Symptoms: email queue stuck. Reset password or OTP email not received. Outlook or Microsoft 365 send fails with an SMTP 535 authentication error [#60218]. A Gmail setup asks for OAuth rather than an app password [#71326]. A user says emails are sent from the wrong address [#63071].
- Likely cause: the Email Account settings are wrong. Gmail needs OAuth, not a password. Microsoft 365 needs a valid auth method. The scheduler or email queue is not running (see cluster 6). The sender address comes from the site default, not the account (fixed by a site config key) [#63071]. Emails are muted on a UAT site [#71488].
- Fix or steps:
  - Open Email Queue and read the Error column for the failed mail.
  - Test the Email Account. Check the SMTP host, port and login method.
  - For Gmail, create the Email Account with method OAuth and service Gmail. Then set up the Connected App and Connected User (Suggested) [#71326].
  - Check the scheduler (cluster 6).
  - For the sender address, the site config key `always_use_account_email_id_as_sender` was added by support (Fixed, manual) [#63071].
- Escalate when: the mail provider blocks sending. Domain or DNS setup for Frappe Mail is needed [#59379]. Reset password links are not delivered on Frappe Cloud (needs staff to check the log) [#60380].

### 8. Login errors, 500 after login, and two-factor (OTP) (about 65 to 100 tickets)

- Symptoms: 500 Server Error or "SessionBootFailed" right after login. "Verifying..." stays on the password reset page [#75522]. The OTP code is rejected with a CSRF session error for all users [#72638]. Login returns 502 when two-factor is on [#83387]. Users go to the last visited page, not Home [#70551].
- Likely cause:
  - A bad value in the user's default workspace causes a 500 on login [#58763, fixed by support].
  - A dashboard chart is missing when the session starts [#71325].
  - Redis is down, so the session cannot start [#76809].
  - OTP had no validity period, which caused the CSRF session error. This was a framework bug (Fixed upstream) [#72638, #72700].
  - A two-factor fix was merged into develop but missed v16. It was backported later (Fixed upstream) [#83387].
- Fix or steps:
  - Ask whether it is one user or all users. Ask for the exact error text.
  - Update the framework to the latest patch for the OTP fix (Fixed upstream) [#72638].
  - Check the user's default workspace and roles.
  - Ask for the email log for the OTP. A missing email is an email problem (cluster 7).
- Escalate when: all users are locked out. Redis is down. The Administrator cannot log in after a migrate [#78809]. Anyone asks for a reset of another user's password or two-factor device (see Hand off).

### 9. Report view, list view and query report errors (about 80 to 125 tickets)

- Symptoms: a report does not load or shows blank columns [#63211]. Report view says "Not permitted" for a link title the user cannot read [#78766]. A chart with Group By fails after you remove the group [#63141]. Unsafe SQL error on CTE queries after v15.111 [#71356]. A query report fails with "Maximum number of tokens exceeded (10000)" [#74000].
- Likely cause: a framework bug fixed in a later release. A custom report returns NaN values from pandas [#64826]. A property setter on the Report DocType stopped the Report list from loading [#62894]. A large IN query built from a custom field exceeds the SQL token limit [#74000].
- Fix or steps:
  - Remove the property setter or customization and retry. If the report works, the customization is the cause (Suggested by agent) [#62894].
  - Update the framework (Fixed upstream) [#63141, #78766, #71356 (fixed in v15.112.0)].
  - For a custom report, do not return NaN values. Replace them with 0 or blank (Suggested) [#64826].
- Escalate when: all reports fail after an update. A SQL token error keeps coming back.

### 10. Custom fields, Customize Form and naming series (about 50 to 130 tickets)

- Symptoms: Customize Form does not save and shows a TimestampMismatch error [#58048]. A new custom field fails with "File size exceeded the maximum allowed size of 100 MB" [#73552]. Document numbers skip, or the counter does not restart per prefix [#56596, #66771, #70725]. A Link field filter does not block a value that is out of the filter [#60350]. UUID naming fails on an old MariaDB [#76539]. Bulk import with explicit names does not move the naming counter, so the next new record fails [#83836].
- Likely cause: a naming series counter is shared when prefixes are blank [#70725, by design]. A Document Naming Rule with conditions gives separate counters [#56596, by design]. Another admin changed the property setter during your edit [#58048]. The database version does not support the UUID naming setting [#76539].
- Fix or steps:
  - Reload Customize Form, then retry the save (Suggested) [#58048].
  - For separate counters, use a Document Naming Rule with conditions (Suggested) [#56596].
  - For separate sequences, give each series its own prefix (Suggested) [#70725].
  - Ask for the MariaDB version before you advise on UUID naming (Suggested) [#76539].
  - For the Link filter gap, a fix is in review (Open) [#60350].
- Escalate when: someone asks to edit a series counter directly across many sites. Customize Form fails with the same error after a reload. The database version must change.

### 11. Data import and export (about 35 to 50 tickets)

- Symptoms: the Data Import template download returns 500 [#58259]. A large import fails with "Internal Server Error" [#70584]. The Export dialog does not open from list view [#70815]. The rename tool upload fails [#68666].
- Likely cause: the template code had a bug, fixed in release 15.102.1 [#63710]. A large file times out in one request [#70584]. The export dialog bug was fixed in a later release [#70815].
- Fix or steps:
  - Update the framework, then retry the template download (Fixed upstream) [#63710].
  - Split a large file into smaller files, then import each one (Suggested by the support team) [#70584].
  - Check the naming counter after an import with explicit names (Open) [#83836].
- Escalate when: an import fails after a split. Data has gone missing after an import.

### 12. API, server scripts and tokens (about 30 to 65 tickets)

- Symptoms: an API method returns an empty object or DoesNotExist [#66552, #69338]. OAuth bearer token refresh fails after an update [#60176]. An API call returns 403 for a logged-in user [#83677]. A datetime field moves by one hour when set through the API during DST [#70346]. A Guest POST fails in CSRF validation [#78607].
- Likely cause: Server Scripts are only on private benches [#70155]. The method path or permission check is wrong. A token permission changed in a release [#60176]. The timezone differs between the global setting and the site [#70346]. A Guest POST CSRF bug in one release [#78607].
- Fix or steps:
  - Check the method path and its permission (Suggested).
  - For timezone, compare the global timezone with the user timezone, then send the value with the time zone (Suggested) [#70346].
  - For token refresh, create a new API key and secret, then try again (Suggested) [#60176].
  - For Server Scripts on a shared bench, move to a private bench (By design) [#70155].
- Escalate when: a 403 happens on a logged-in API user after an update [#83677]. A Guest POST fails in CSRF after an update [#78607]. A token refresh fails in a release.

### 13. Bench commands, app install and deploy failures (about 25 to 90 tickets)

- Symptoms: `bench migrate` exits with status 1 [#75623]. `ModuleNotFoundError: pkg_resources` during migrate [#67793, #67825]. An app install fails in the bench [#60031]. Assets return 404 after a bench build [#66439]. A deploy stops with "No space left on device" [#71818, #75087].
- Likely cause: the app is not on the version the bench group has. A dependency version does not match [#60615]. Assets were not built [#58298]. A deploy build container runs out of disk (Frappe Cloud side) [#71816, #75087].
- Fix or steps:
  - Framework commands (standard, not from tickets): `bench --site <site> migrate`, `bench build`, `bench --site <site> clear-cache`, `bench update`, `bench get-app`, `bench --site <site> install-app`.
  - Broken assets: run Rebuild Assets from the bench menu or run `bench build`. This worked in a wiki case (Verified) [#58298].
  - On Frappe Cloud, update the bench group and then the site before you install an app [#60031, #67825].
  - If a deploy fails because of disk space, retry once. If it fails again, escalate (Fixed upstream for the cases listed) [#75087].
- Escalate when: a deploy fails again after a retry. A migrate fails with no clear error. An automated bench update removes data [#77301].

## Known bugs and limits

- 2FA OTP login fails with a CSRF session error after an update. Fixed upstream. [#72638]
- 2FA login returns 502 for every password login. Fixed in PR 42643 and backported to v16. Resolved. [#83387]
- Desk icons and sidebar sync issues. Fixed in several releases. Status: Fixed upstream. [#57789, #58494, #71168]
- Report link titles not readable by user return "Not permitted". Fixed in v15.121.2. Fixed upstream. [#78766]
- Unsafe SQL error on CTE queries after v15.111. Fixed in v15.112.0. Fixed upstream. [#71356]
- Letterhead missing on reports. Fixed in a release around v15.97.0. Fixed upstream. [#58130]
- Chrome PDF missing libraries on a staging server. Closed by the ticket owner. Unknown root fix. [#74397]
- wkhtmltopdf "ConnectionRefusedError" on query reports. Not reproduced by the team. Unknown. [#71036]
- Chrome PDF startup timeout. Open, access request pending. Open. [#80937, #80938]
- Link field filter does not block out-of-filter values. Fix in review. Open. [#60350]
- Data import with explicit names does not move the naming counter. No fix in the ticket. Open. [#83836]
- Shared document list view returns 403 when a Link field points to a hidden doctype. Ticket closed with no clear fix. Unknown. [#78647]
- Automated bench update deleted a UI-made workspace and records. No fix in the ticket. Unknown. [#77301]
- Timezone shift on DateTime via API during DST. No fix in the ticket. Unknown. [#70346]
- Customer role added to every user. Blocked until the site is updated. Unknown. [#74583]
- Error Log grows large and slows the site. No product fix. Must be cleaned by hand. Known limit. [#68357]
- Naming series with blank prefixes share a counter. By design. [#70725]
- Document naming counter does not restart per combination. By design. Use a Naming Rule. [#56596]
- Server Scripts only on private benches. By design. [#70155]
- Version 14 and older are not supported. By design (end of life). [#60995]
- MariaDB 10.6 end of life and MariaDB 13.0.2 compatibility. The team did not confirm compatibility. Planned work. Do not promise a version. [#65884, #82646]
- Feature requests (not bugs): OTP app enrolment without email [#84205, #84250], impersonation email notice [#57796], Mandatory Depends On on server save [#84203], restrict IP on User [#58062].

## Hand off to a person

Send these to a human. The assistant must not handle them alone.

- Billing, refunds, plan changes, and plan limits (Unsupported Plan and Billing types).
- Account access: an admin is locked out, a System Manager role is lost, a password or two-factor device must be reset for someone else [#82407, #75522].
- Data recovery: a restore from backup, a deleted workspace or records, a failed backup restore, a large data delete [#80471, #77301, #77025].
- Security reports and vulnerability questions. Route these to the security team, not the public support flow.
- Feature requests and product direction [#84205, #84203].
- Customization work: customer code, custom app debugging, or a request outside standard support.
- Server-side work: server size, RAM or disk, worker counts, MariaDB upgrades, region moves [#62030, #65884, #76844].
- Partner, sales and on-premise questions [#79782, #81647].
- Deploy pipeline failures that repeat after a retry on the platform side.

## Ask the user first

Collect these facts before you answer.

- Product and version: the framework and app versions (the App Versions list), and whether the site is v15 or v16.
- Hosting: Frappe Cloud, private bench, or self-hosted.
- What changed: the last update, migrate, new app install, customization, or data import, and when it started.
- Exact error text, with the traceback if one is shown.
- Who is affected: one user, one role, or all users. Which roles the user has.
- Steps to reproduce, and whether it happens on a staging site.
- For PDFs: the print format name and the PDF generator set in Print Settings.
- For email: the Email Account type (SMTP, Gmail OAuth, Microsoft 365) and the error in Email Queue.
- For login: whether the user gets the password page, the OTP page, or an error after login.
- For a report: the report name, the filters used, and the number of rows.
