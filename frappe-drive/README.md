---
title: "Frappe Drive"
slug: "frappe-drive"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-09"
period_end: "2026-11-27"
ticket_count: 27
summary: "Frappe Drive is the file storage app. It stores folders, files, teams, and shares. It runs on Frappe Framework and can keep files on local disk or on S3 storage. Tickets are mostly about folder errors, sharing, storage setup, and upgrade problems."
---

# Frappe Drive

Frappe Drive is the file storage app. It stores folders, files, teams, and shares. It runs on Frappe Framework and can keep files on local disk or on S3 storage. Tickets are mostly about folder errors, sharing, storage setup, and upgrade problems.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Tickets for this product: 27 (count from the digest).
- By type: Bug 11, To Validate 10, Functional Query 2, Deploy issues 2, Customization 1, no type 1.
- By status: Closed 23, Replied 3, Resolved 1.
- Cluster counts below are approximate. They come from keyword matches, and the clusters overlap.

## Common problems

### 1. Folder creation errors and internal errors (about 5 tickets)

Symptoms: The user gets an "internal error" when creating a folder. A folder cannot be created inside another folder. A migration fails after a backup restore.

Likely cause: Storage is not configured. The S3 bucket was not set (#57118). The S3 endpoint was wrong (#57742). A folder was renamed without its subfolders, so the data is out of step (#57969). A restore runs a migration patch that fails (#57375).

Fix or steps:
- Check the storage settings: bucket name, endpoint, and key set-up. Share only the type and the error text, not the values. Suggested (#57118, #57742).
- If a folder structure is out of step after a rename, a person must fix the data (#57969).
- For a migration that fails after a restore, hand off to a person (#57375).

Escalate when: A migration fails after a restore, or the folder data needs a fix.

### 2. Sharing and permissions (about 6 tickets)

Symptoms: An admin cannot change "Can view" to "Can upload" on a shared folder. A user cannot share. A folder shared with all users is not visible to them. Team members cannot upload into a folder shared from outside the team.

Likely cause: Sharing one folder with each user is fragile. Sharing with a team is the supported way (#60915). The admin needs the right role on the folder or team (#59555). A team upload bug was fixed in a later release (#70786).

Fix or steps:
- Share with a Drive Team, not with each user (#60915). Suggested.
- Check that the user is an admin of the folder or team, then retry the change (#59555). Suggested.
- For team uploads into a folder shared from outside the team, update Drive. The fix was pushed (#70786). Suggested.
- One share problem was solved on a call. The user had signed in to another account (#60654). Check the signed-in account first.

Escalate when: A permission question involves sensitive files on a live site. Hand off.

### 3. Files missing, not previewing, or uploads failing (about 5 tickets, one incident)

Symptoms: Files show in the list but are missing on disk. Preview or download shows "file not found". Some members cannot upload. Some members cannot create folders.

Likely cause: One storage sync action in October changed file records for several users. A Drive update fixed the issue and repairs files that show "file not found" (#80501, #80267, #80898, #81503).

Fix or steps:
- Update Drive on the bench group from the Frappe Cloud dashboard. The update repairs the files that show "file not found" (#81503). Verified: the agent confirmed uploads and new folders worked again after the update (#80267, #80898).
- Ask admins not to run "Sync from disk" unless support asks them to (#80501). Suggested.
- If files are still missing after the update, escalate.

Escalate when: Files are still missing after the update. A person must check the data and any recovery.

### 4. Background jobs and error logs (about 5 tickets)

Symptoms: A scheduled job fails with a missing column "valid_until" on Drive Permission (#77805, #78454, #79641). Drive writes many error logs (#77480). The Drive scheduler fails with a traceback (#83668). A Drive team cannot be deleted and shows "Invalid field type" (#83704).

Likely cause: The Drive code and the database schema are out of step after an update (valid_until). Some errors are bugs in Drive (#77480, #83668).

Fix or steps:
- Update Drive to the latest release. The error-log bug was fixed in a later release (#77480). Suggested.
- For the missing valid_until column, update Drive so the migration adds the column (#77805). Suggested.
- For the team that cannot be deleted, the bug is still open in the digest (#83704). Unknown.

Escalate when: The scheduler keeps failing after the update.

### 5. Deploy and install failures (about 4 tickets)

Symptoms: The install fails on a private bench with an AttributeError about a module named lib (#71265). A deploy of Drive fails. A security banner says Drive needs an update on bench groups that do not use Drive (#81513).

Likely cause: A release was missing a version bump, and an emergency fix was pushed first (#71265). The security banner is shown to every member of the team, not only the bench groups that have Drive (#81513).

Fix or steps:
- Update Drive to the release with the version fix, then retry the install (#71265). Suggested.
- For the security banner, explain that it covers the whole team. Send the details to a person (#81513).

Escalate when: Any question about the security banner. Hand off.

### 6. Storage quota shows the wrong limit (about 1 ticket)

Symptoms: The home page shows a 5 GB storage limit, but the plan is 100 GB (#74939).

Likely cause: A per-team setting in the Drive Team doctype (#74939). The agent named this as the place to change it.

Fix or steps: An admin changes the storage limit in the Drive Team doctype in the desk. Suggested.

Escalate when: A plan or billing change is needed. Hand off.

### 7. Slow listing of large folders (about 1 ticket)

Symptoms: The file list takes a long time to load. One folder had about 1,800 files (#57283).

Likely cause: Drive lists the whole folder at once. Infinite scroll was planned, but the digest does not show it released.

Fix or steps: Move files into sub-folders to make the list smaller. Suggested.

Escalate when: A folder does not load at all.

## Known bugs and limits

- Large folders load slowly until infinite scroll ships (#57283). Open.
- Copy and move: the digest does not give a clear answer on what is supported (#61408, #76891). Unknown.
- The old GitHub repo is kept for maintenance only (#76891). By design.
- WebDAV on a custom site redirects on a trailing slash (#82143). Replied, with the team.
- The Drive scheduler bug (#83668) and the team deletion bug (#83704). Replied, not confirmed fixed.
- The security banner on bench groups without Drive (#81513). Closed after the explanation.

## Hand off to a person

- Security banners and security reports.
- Missing or deleted files, data recovery, and restore problems (#57375).
- Storage or plan changes that need billing.
- Feature requests: copy and move, infinite scroll, and WebDAV options.
- Custom WebDAV or reverse proxy set-ups on a customer's own domain.
- Any change to who can see sensitive folders.

## Ask the user first

- Drive version and Frappe Framework version.
- Frappe Cloud or self-hosted.
- Storage type: local disk or S3. Do not ask for or write the bucket name, endpoint, or keys.
- Whether the user is a Drive admin or a member of the team.
- The exact error text, copied in full.
- What changed: an update, a restore, a rename, a "Sync from disk", or a storage change.
- Whether one user or all users are affected.
- The folder or team name, if the team needs it to look up the case.
