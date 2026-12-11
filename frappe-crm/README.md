---
title: "Frappe CRM"
slug: "frappe-crm"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-06"
period_end: "2026-12-10"
ticket_count: 287
summary: "Frappe CRM is the sales app for leads, deals, tasks, calls, and emails. It runs on Frappe Framework and often works with ERPNext. When a deal is won, it can create a customer, quotation, or sales order in ERPNext. Most support tickets come from installs and updates, user access, and the sync with ER"
---

# Frappe CRM

Frappe CRM is the sales app for leads, deals, tasks, calls, and emails. It runs on Frappe Framework and often works with ERPNext. When a deal is won, it can create a customer, quotation, or sales order in ERPNext. Most support tickets come from installs and updates, user access, and the sync with ERPNext.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Tickets for this product: 287 (count from the digest).
- By type: To Validate 131, Bug 77, Functional Query 14, Customization 14, Feature Request 8, no type 7, Deploy issues 6, UI/UX 4, How to 4, Data Issue 4, Internal 3, Unsupported Application 2, Site Related 2, Service Request 2, Sales Query 2, Non Replicable 2, Invalid 2, Version Upgrade 1, Subscription/Renewal 1, Performance 1.
- By status: Closed 251, Resolved 22, Replied 5, Awaiting Approval 6, Open 3.
- Cluster counts below are approximate. They come from keyword matches on subjects and text, and the clusters overlap.

## Common problems

### 1. Install, deploy, or upgrade fails (about 25 tickets)

Symptoms: The bench deploy fails. Errors include "Vite not found", an incompatible Node version, "Node >=20 required", "invalid app release", or "incompatible app version". Upgrades to a new major version fail.

Likely cause: The bench uses an old Node version, an old CRM build, or a Frappe Framework version that is too old for the CRM release. A cached build can also repeat the old error.

Fix or steps:
- Check the Node version on the bench. Use Node 20 or later. Node 24 was used in replies (#62097, #62814, #74998).
- Update the CRM app to the latest release on the bench group, then deploy again. "Vite not found" was fixed in CRM v1.57.5 (#57276). Suggested.
- Retry the deploy without the build cache if the same error repeats (#57726).
- If the error says the framework is too old, update Frappe Framework first (#84445, #72697). Suggested.
- Verified: a deploy succeeded after the Node version was set to the right value (#62104, #62814).

Escalate when: The deploy still fails after the update, or the failure happens during a site migration on a live site.

### 2. Users, roles, and lead visibility (about 20 tickets)

Symptoms: A disabled or removed user still shows in CRM settings. A sales user sees leads owned by others. A user cannot import, edit tasks, or invite others. Assigned users cannot edit a deal.

Likely cause: The user still has a role outside CRM that grants access. For example, a role profile with the Sales User role blocks removal (#57434). The Lead Owner field can give access even when a user permission is set (#61718, #66081). A stale share record can also block edits (#76454).

Fix or steps:
- To remove a CRM user, remove the Sales User role from the user's role profile first. Then remove the user in CRM settings (#57434). Suggested.
- To limit leads to the owner, check the Lead Owner field, not only the user permission (#61718). The agent found the owner was the cause.
- For import, the user needs import permission. Check the Role Permission Manager in the desk (#65132). Suggested.
- For an assigned user who cannot edit, the agent gave a clean-up of stale share rows (#76454). Check with the site admin before deleting any rows.
- Invitations that expired with no email were checked by the agent (#78851). Unknown cause. Error 417 on invite was marked resolved, but the digest does not give the cause (#73965).

Escalate when: Inviting users still fails (#81886 is open). Visibility problems stay after the owner check. Any change to a user's access on a live site needs the site admin.

### 3. Lead to deal, and deal to customer, quotation, or sales order (about 20 tickets)

Symptoms: "Convert to Deal" fails. A deal set to Won does not create a customer. A quotation has no customer. The error "Frappe CRM data synchronization is not enabled" shows on ERPNext. A TypeError about ignore_permissions appears after a bench update.

Likely cause: ERPNext and the CRM app are not on matching releases. A custom server script on Deal blocked the convert call (#63124). A hardcoded customer group clashed with new ERPNext checks (#66824). Data sync between CRM and ERPNext is off.

Fix or steps:
- Update CRM and ERPNext to matching latest releases (#59892, #70196). Suggested.
- Disable custom server scripts on Deal, then test the convert again. Fix the script after the test. Suggested: the agent said conversion should work with the script off (#63124).
- Turn on CRM data sync in the ERPNext settings for the Won flow (#73478). Suggested.
- When a quotation opens with no customer, the customer does not exist yet in ERPNext. Create it first (#74401). Suggested.
- The TypeError about ignore_permissions followed a bench update. Update the CRM app to the release that matches the framework (#71122, #71242). Suggested.

Escalate when: The error stays after both apps are on matching latest releases, or the log shows a Python traceback from ERPNext code.

### 4. Email, WhatsApp, and Facebook or Meta lead sync (about 16 tickets)

Symptoms: Emails stop syncing. Incoming emails do not arrive. WhatsApp messages or templates do not send or show. Facebook or Meta leads do not come in.

Likely cause: The email account setup is wrong (#66968). A null subject field broke email receive (#71294, bug, no fix in the digest). WhatsApp fixes were released in later versions (#66127). Some Meta lead data has no "values" key (#79955).

Fix or steps:
- Check the email account settings, including login and port. The agent pulled the emails by hand and said new mail would sync (#71946).
- Plain IMAP is not the same as Gmail or Outlook. Check the mail setup in CRM settings (#59510). Suggested.
- For WhatsApp, update CRM and the bench, then check the template field names (#63051, #66127). Suggested.
- For Facebook sync, check the page and form link. Ask for a screenshot of the sync log. Unknown fix for #79955.

Escalate when: Facebook sync still fails after the update (#79955 and #67681 have no clear fix). Email data was deleted from a customer's mail server (#66830) needs a person.

### 5. Lists, filters, kanban, and dashboards (about 16 tickets)

Symptoms: Quick filters do nothing. Lead or deal lists are blank until a refresh. The kanban board does not load. Search does nothing. Dashboard charts show wrong values.

Likely cause: Quick filters broke in v1.79 and were fixed in later releases (#74937, #75174). Search came in v1.81.0 (#74546). A filter saved on the view hides records (#75139). The kanban error came from a version mismatch (#69699). Built-in dashboard charts use fixed logic (#61522).

Fix or steps:
- Update the CRM app to the latest release. Suggested.
- Before you say a record is missing, clear any filter on the view. The agent found a filter was the cause (#75139).
- For dashboard charts, say the built-in charts are fixed in code. Embedded dashboards from Frappe Insights are planned (#61522).

Escalate when: Lists fail on a current release with no filter set.

### 6. Mobile and tablet layout (about 10 tickets)

Symptoms: The lead creation form cannot scroll on a tablet or iPad. Fields look missing on a phone. A popup is cut off.

Likely cause: Layout bug in the portal form on small screens (#75385, #81443). The digest gives no fix for these.

Fix or steps: Ask for the device, OS, browser, and screen size. Ask the user to check the same record in the desktop view, so you know the data is there. Check for a later CRM release.

Escalate when: The problem repeats on the latest release. Send it to a person with the device details.

### 7. Import of leads and contacts (about 8 tickets)

Symptoms: Import shows partial success, a permission error, or a system error on large files.

Likely cause: The user has no import permission (#65132). Large files fail in the CRM import tool (#66662). Column headers do not match the template (#65545). Custom fields are not in the template (#66482).

Fix or steps: Use the desk Data Import tool for large files (#66662). Use the template from the import dialog (#65706). Check import permission first (#65132).

Escalate when: Import still fails with a traceback after the template is used.

### 8. Calls (Twilio or Exotel) (about 6 tickets)

Symptoms: "Make a call" does nothing. The browser shows "Token must be string". Call logs show the wrong duration or "Unknown" caller. A recording does not play.

Likely cause: Telephony is not set up in CRM settings (#59901). The provider keys are wrong. A call from a secondary number shows as Unknown (#69113).

Fix or steps: Set up the telephony provider in CRM settings and check the keys. Ask which provider is used. Re-test a call after the change.

Escalate when: The Twilio token error (#57618) or another provider error stays after the settings are checked. That fix needs Frappe to get access to the site, so hand off.

## Known bugs and limits

- Dashboard charts use hardcoded logic. By design for now (#61522).
- Blog and newsletter are separate in v16 (#59863). By design.
- The old CRM module inside ERPNext is removed in v17. Use the Frappe CRM app (#66722). By design.
- Plain IMAP mailboxes are not handled like Gmail or Outlook (#59510). Limit.
- Push notifications are not supported as of the reply (#68185). Limit.
- Multi-company support and a per-company sales hierarchy are on the roadmap (#72140, #77929). Feature requests, open.
- The call log list does not refresh after an edit (#84566). Fix in review, not released.
- Unable to invite users (#81886). Open.
- The dashboard currency stays at the first currency set (#62817, #82775). By design for the first set. The JOD case is open.
- The UI opens in the system theme after an update (#84808). Fix in review.
- Large data loads are slow (#73024). Limit: use filters.
- Facebook sync KeyError for leads with an inbox_url field (#79955). Closed with no fix in the digest. Unknown.

## Hand off to a person

- Billing, trial, subscription, and paid plan questions (#58262, #62365, #71975, #72054).
- Account access, login problems, impersonating a user, and admin accounts.
- Data recovery, backup restore, and database size (#59420, #74990, #64630).
- Security reports and security banners (#81513).
- Feature requests (#68181, #72114, #62882).
- Server, bench group, or infrastructure issues, including suspended sites and deploys paused by a server incident (#62395, #84401).
- Twilio token error that needs site access (#57618).
- Custom code, custom doctypes, and custom server scripts beyond a simple check.
- Email content taken from a customer's mailbox.

## Ask the user first

- Frappe CRM version (from the app's version or the bench group).
- Frappe Framework and ERPNext versions.
- Node version on the bench, if a deploy failed.
- Frappe Cloud or self-hosted.
- The exact error text, copied in full, and the step where it fails.
- What changed: an update, a migration, a new app install, a new user, a role change, or a settings change.
- Whether one user or everyone is affected, and that user's role.
- Device, browser, and screen size, for layout issues.
- For calls: the telephony provider. For email: the provider and login type. For WhatsApp or Facebook: whether the integration was set up by the user.
