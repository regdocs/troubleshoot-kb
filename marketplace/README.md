---
title: "Marketplace"
slug: "marketplace"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-01"
period_end: "2026-12-09"
ticket_count: 204
summary: "The Frappe Cloud Marketplace is the app store for Frappe apps. A site owner installs an app from it onto a site. The app must be on a version the site can use. A publisher lists an app here, adds a version for each Frappe version, and submits each release for review. An audit runs on each submitted "
---

# Marketplace

The Frappe Cloud Marketplace is the app store for Frappe apps. A site owner installs an app from it onto a site. The app must be on a version the site can use. A publisher lists an app here, adds a version for each Frappe version, and submits each release for review. An audit runs on each submitted release. The Marketplace team approves the release before it is listed.

## Scope

- Period covered: 2026-01-01 to 2026-12-11.
- Ticket count for this product: 204 (from the digest).
- Breakdown by ticket type (from the digest): Marketplace App 107, To Validate 26, Bug 14, Deploy issues 12, no type 10, Site Related 7, FC Marketplace 6, How to 4, Version Upgrade 3, Invalid 3, Unsupported Application 2, Feature Request 2, FC Invoice/Billing 2, Customization 2, Service Request 1, Performance 1, Non Replicable 1, Duplicate 1.
- Status (from the digest): Closed 184, Resolved 16, Open 3, Replied 1.
- The counts are approximate. A ticket can match more than one cluster.
- About 74 tickets are automatic "ready for review" notices. They have no user text. Count them as queue items, not as user problems.

## Common problems

### App is waiting in review

About 100 tickets, counting the automatic notices (about 74) and the follow-ups (about 30). Peak: the notices came mostly in January to April. Follow-ups were most common in August to October.

Symptoms: The publisher says the app is "In Review" or "Awaiting approval" for days or weeks. The publisher asks for a status update. The release is submitted, but it is not listed.

Likely cause: The review is manual. It waits for a Marketplace team member. Waits in these tickets ran from a few days to about six weeks. A release can also wait because the audit has failures.

Fix or steps:
1. Check the audit report for the release first (see the next cluster). A failed audit blocks the review.
2. If the audit passes, tell the publisher the release is in the queue. Do not promise a date.
3. If the wait is long and the audit passes, send the app name and the release to staff. Many of these were approved after a short follow-up (for example 74291, 80253, 80310).

Escalate when: the audit passes and the release waits more than about two weeks, or the publisher reports a wrong decision. Refs: 74291, 76615, 79390, 80253, 80310, 81782, 82947, 84163.

### Audit fails or does not run again

About 25 tickets. Titles: "Releases shows audit fail", "Audit report flagging working links as broken", "How do I submit for audit again".

Symptoms: The release shows "Audit fail". The publisher fixed the code but the audit did not run again. The audit shows a broken link that works in a browser.

Likely cause: A release fails when the audit finds a problem in the code or the listing. A change to the listing metadata alone does not start a new audit. Broken link checks can flag valid links (known issue, see below).

Fix or steps:
1. Open the Audit Report tab for the app. Use the Fail link on the release to see the findings. The audit report shows each finding.
2. Fix each finding in the code. Commit the fix to the branch for the Frappe version.
3. Submit a new release from the new commit. The audit runs on submit. A metadata-only change does not run it.
4. If a link check fails on a working link, say so in the ticket. Staff check the report.

Escalate when: the audit still fails after the findings are fixed, or the audit does not start after a new release is submitted. Refs: 67399, 68362, 70647, 75803, 77137, 82006.

### Frappe version support and branches

About 35 tickets. Titles: "Unable to select version-16 branch", "Cannot add version 16 to the Marketplace app", "Version 16 compatibility", "Cannot add version support".

Symptoms: The branch for the newer Frappe version is missing from the list. Adding the version fails. The release for the new version is not approved. The app shows only the old version.

Likely cause: The branch was not in the list, or the version-support step needs staff. Some cases came from an orphan App Source left by an earlier app (59587). Some came from a UI problem in the version list (57744).

Fix or steps:
1. Check that the branch exists on GitHub. The name must match the Frappe version, for example version-16.
2. Add the version in the app's version support, then submit a release for it.
3. If the branch is not in the list, ask staff to add it. Staff added the version-16 branch in several cases (57744, 73269).
4. Keep the version tags the same across branches. Staff asked for this after a fetch problem (71645).

Escalate when: the branch exists and the list still does not show it, or the release for the new version is not approved after the audit passes. Refs: 57744, 59587, 70550, 70739, 73269, 80872, 81999.

### App name conflicts and duplicate listings

About 8 tickets. Titles: "Error: app already exists", "Name conflict with another app", "Multiple apps with the same name", "superseded app needs removing".

Symptoms: Adding an app fails because the name is in use. A draft app already has the name. A new app cannot use a name taken by another publisher.

Likely cause: App names must be unique. A draft from an earlier try keeps the name.

Fix or steps:
1. Check for an earlier draft with the same name in the publisher's account. Rename it or delete it.
2. If another publisher owns the name, pick another name. Staff cannot give a name to a second publisher.
3. For an old listing that is replaced, ask staff to disable the old one. Ticket 80484 was closed after the old listing was disabled.

Escalate when: the name is free and the error still shows. Refs: 58851, 59502, 61666, 76114, 80484.

### App does not install or does not show on a site

About 30 tickets. Titles: "Unable to install app", "App not in the Marketplace", "App not compatible", "Install app section is empty", "ModuleNotFoundError on install".

Symptoms: The app does not show under Apps on the site. The install fails. The app says "not compatible". The install fails with a module error. The app is missing after an upgrade of the site plan.

Likely cause: The bench was not deployed after the app was added to the group, so the app is not on the bench yet. A private repo app added to a bench group does not show until the bench is deployed (78622). The app is not in the release group for the site's version (78894). The app name in the listing does not match the module name inside the code (84041, 84600). A dependency app was removed (74945, 75140).

Fix or steps:
1. Open the bench group. Check that the app is in the group and that the group is on the site's version.
2. Deploy the bench. Look for the "Updates Available" button at the top right.
3. Check the app name in the listing against the module folder name in the repo. If they differ, add a new app. Deleting and adding the same version again does not fix it (84041).
4. Install the dependency app first if the error names one.

Escalate when: the app is in the group, the bench is deployed, and the install still fails. Refs: 57890, 63340, 66442, 78622, 78894, 79172, 84041, 84600.

### Site update or migrate fails

About 30 tickets. Titles: "Update apps failed", "Incompatible Node version", "India compliance patch breaks migrate", "Orphan workspace after app removal", "Old custom fields not updating after upgrade".

Symptoms: The update fails with an incompatible version error. The migrate step breaks after a patch. A workspace from a removed app stays on the site. Custom fields do not update.

Likely cause: The app needs a Node or Frappe version the bench does not have. A patch in an app failed on migrate (fixed in a later release of that app, 76252). A removed app can leave its workspace behind (60841).

Fix or steps:
1. Read the first error line of the update log.
2. Update the app to the latest release that works with the site's version. For India Compliance, use the release that fixes the patch (76252).
3. For a leftover workspace after an app is removed, ask staff. Staff deleted the leftover workspace in one case.
4. Re-run the update after each fix.

Escalate when: the update fails with the latest release, or the site is down after a migrate. Refs: 59168, 61324, 62098, 76252, 60841, 81250.

### GitHub connection, repository and ownership

About 20 tickets. Titles: "Add a new Marketplace app shows only Connect to GitHub", "Can't add apps in Marketplace", "Change the repository URL of a published app", "Transfer app ownership".

Symptoms: The "Add a new Marketplace App" screen only shows Connect to GitHub, even when the GitHub app is installed. The repository of a published app must change. An app must move to another account.

Likely cause: The Frappe Cloud GitHub app is installed on another organisation, or the link is stale. A repository change on a published app needs staff.

Fix or steps:
1. Uninstall the Frappe Cloud GitHub app from the organisation where it is wrongly installed. Then connect again with Connect to GitHub (65940).
2. For a repository URL change, staff can update the links on the listing (66867). Some cases were closed as a new submission was made (76937).
3. For ownership transfer, send the request to staff. Do not do it through the chat.

Escalate when: the GitHub connection still fails after a reconnect, or the transfer or repository change needs an account check. Refs: 59908, 65940, 66867, 76882, 76937, 79366.

### Billing, payouts and subscriptions

About 18 tickets. Titles: "Incorrect recurring charge for an app subscription", "Payout shows as draft", "Charged without a plan", "Paid app publishing".

Symptoms: A site is billed for an app it does not use. A payout shows as Draft and has no setting. A subscription shows an unexpected charge.

Likely cause: The digest does not state the cause for most cases. One wrong charge was removed and refunded as credit (73469). Paid apps are not listed yet (see Known limits).

Fix or steps:
1. Do not change billing in the chat. Send the case to billing staff.
2. Give staff the site, the app and the invoice line. Do not post card or bank details.

Escalate: Always. Refs: 64004, 72590, 73469, 84187.

### Listing content and visibility

About 13 tickets. Titles: "Logo gets mangled", "Apps not visible on the app list", "Category section missing", "Wiki app not in apps list".

Symptoms: The logo upload shows a broken image. An app is missing from the apps list. A listing does not publish after a review.

Likely cause: A bug in the logo upload (fixed in 76756). Some apps need a role to show. The Wiki app needs the Wiki Manager role for the user (79919). A missing category blocked a review (68808).

Fix or steps:
1. Re-upload the logo. Check the file type and size.
2. For a missing app on the list, check the user has the needed role.
3. Fill in every required listing field (category, description, install steps) before you submit for review.

Escalate when: the logo still fails after a re-upload, or the listing is missing after the review. Refs: 68808, 76756, 79919, 79986.

### Removing, disabling or replacing an app

About 15 tickets. Titles: "Remove the app from the Marketplace", "Delete last app submission", "Superseded app needs removing".

Symptoms: The publisher wants an app removed. A wrong submission needs deleting. A new app replaces an old one.

Likely cause: Only staff can disable or delete a listing.

Fix or steps:
1. Ask the publisher which app and which submission.
2. Send the request to staff. Staff disable the listing (73018, 80484) or delete the last submission (73527).

Escalate: Always. Refs: 73018, 73527, 80484.

### Third-party apps and out-of-scope questions

About 15 tickets. Titles: "Shopify integration", "WooCommerce app not supported", "WhatsApp notification setup", "Retail POS not working", "Twilio app update".

Symptoms: A user asks about an app that is not from Frappe. A user asks for a feature the Marketplace does not have.

Likely cause: Many apps are made and supported by their publisher. Some are community apps supported through GitHub issues (80880).

Fix or steps:
1. Check whether the app is on the Marketplace. If yes, tell the user to contact the publisher.
2. For a community app, point the user to its GitHub issues.
3. For a feature request, log it for the product team. Do not promise a date.

Escalate when: the user says the app is a Frappe app and the publisher is not known. Refs: 56886, 71391, 71459, 71297, 73262, 73619, 60618, 57099.

## Known bugs and limits

- The audit does not run when only listing metadata changes. Open, known issue (75803).
- The version-16 branch sometimes does not show in the version list. Open for some cases (57744). Staff add it by hand.
- Each Marketplace app name is fixed once listed. Changing the module name needs a new app (84041). By design.
- Only public apps can be listed. Paid apps are not supported yet (72590). By design.
- A subscription on the team's own apps is not billed to the team (61659). By design.
- Notifications when a customer subscribes to a paid plan are not in the product. Feature request filed upstream (57099). Open.
- Review time is manual. Some waits ran to about six weeks (81782). Open.
- The GitHub connection flow for the Marketplace is being reworked (61652, 65439). Open.
- HSN or SAC codes missing from an invoice. Staff asked the customer to add a billing contact (75371). Status: Unknown from the digest.
- Logo upload bug (76756). Fixed.
- India Compliance patch failing on migrate (76252). Fixed in a later release of that app.
- Leftover workspace after an app is removed (60841). Fixed for that case by staff. The general cleanup is not in the digest. Unknown.

## Hand off to a person

The assistant must not handle these alone. Send them to a person on the support team.

- Billing, refunds, credits, and payouts. Examples: a wrong recurring charge (73469), a payout in draft (64004), a charge with no plan (84187).
- Account access and team changes. Examples: switching a team to reach the Marketplace (77222), access to a publisher account.
- Review decisions. Only the Marketplace team approves or rejects a release. The assistant must not say an app will be approved.
- Removing, disabling or deleting an app (see the cluster above).
- Ownership transfers and repository changes on a published app.
- Security reports about an app. Send them to the security intake. Do not discuss details.
- Feature requests, pricing questions and partner programme questions. Examples: pricing visibility (77385), partner tier change (84090).
- Site incidents that are not about the app: site down or 503 (62206), high database usage (81250), a failed deploy.

## Ask the user first

Collect these facts before the assistant gives any steps:

- Whether the user is the publisher or a site owner who wants to install an app.
- The app name as it shows on the Marketplace, and the GitHub repository it comes from.
- The Frappe version the app targets (for example version 15 or version 16) and the branch name.
- The site's Frappe version and the app's version on that site. The site name is not needed in public replies.
- For review questions: the date of the submission, the release name, and the audit report status (pass or fail, with the first finding).
- For install errors: the exact error text, and whether the bench was deployed after the app was added to the group.
- For update errors: the first error line of the update log and the last change made to the site.
- For GitHub errors: whether the GitHub app is installed, and on which organisation.
- Whether the user already opened a ticket for the same app, and the ticket number if so.
