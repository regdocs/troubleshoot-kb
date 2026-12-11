---
title: "Raven"
slug: "raven"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-09-24"
period_end: "2026-12-04"
ticket_count: 15
summary: "Raven is the chat app for Frappe. Users chat with each other inside a Frappe site. It is installed on a bench or on Frappe Cloud like any other app. Most problems in the tickets are about install, update, or the mobile and Desk views."
---

# Raven

Raven is the chat app for Frappe. Users chat with each other inside a Frappe site. It is installed on a bench or on Frappe Cloud like any other app. Most problems in the tickets are about install, update, or the mobile and Desk views.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Tickets: 15 (counts from the digest).
- Breakdown: Bug 7, Deploy issues 3, Site Down 2, Feature Request 1, UI/UX 1, How to 1.
- Status: 13 Closed, 2 Resolved.

## Common problems

### Site down, error or login failure after a Raven update (4)

- Symptoms: the site shows a traceback or an error page after an update. Login fails. The chat page says "The site answered with an error."
- Likely cause: the update pulled new code but migrate did not run [81118, verified]. On Frappe v15, CORS was set in a way that broke the chat page [81130]. One site had an unfinished migration on the Cloud side [81622].
- Fix or steps:
  1. Check that the update ran migrate. On Frappe Cloud, a new deploy runs migrate. Self-hosted: `bench --site <site> migrate`. [81118, verified]
  2. On v15, pull the latest Raven commit, which has the CORS fix (Raven PR 2329), then check again. [81130, suggested]
  3. If the site is still down, collect the full traceback before you answer.
- Escalate when: the site is still down after migrate and the latest Raven commit. The traceback points into Frappe core [81120, no reply].

### Install or deploy fails on the bench (3)

- Symptoms: the "Install Apps" step fails on deploy with an "Incompatible Node Version" error. Or the install stops with a missing role error.
- Likely cause: Raven needs Node 22.13 or above [81913]. A role from another app (for example "Course Creator" or "Moderator") was missing from the Role list, so the install stopped [80433].
- Fix or steps:
  1. Set the bench Node version to 22.13 or above. [79264, verified: the customer fixed Node and closed the ticket.]
  2. For a missing role, create the role in the Role list, then retry the install. [80433, suggested]
- Escalate when: the install still fails with Node 22.13 or above, or the error names a different app.

### Chat not visible in Desk, or Raven missing from the app list (2)

- Symptoms: no chat window in the Desk. Raven or Wiki does not show in the Apps list after install.
- Likely cause: the Desk integration was removed from Raven. The "Show Raven on Desk" check is deprecated and does nothing [80327]. The missing-app-list case has no reply and no known cause [79917].
- Fix or steps: tell the user that Raven runs as its own web app, not inside Desk. Ask them to open it from the browser or from the PWA. [80327, suggested]
- Escalate when: the app is installed on the site but still missing from the app list after a reload.

### Messages fail, or the mobile app will not save the site URL (2)

- Symptoms: sending a message shows a DocType permission error. The site URL in the mobile app shows an error and does not save.
- Likely cause: the old mobile app is deprecated [79856]. A custom login page layout broke the mobile view [79640 reply]. The permission error has no known cause [79640].
- Fix or steps:
  1. Use the PWA instead of the old mobile app. Install it from the browser. [79856, suggested]
  2. Ask the user to check any custom changes to the login page. [79640, suggested]
- Escalate when: a user with the right role still gets the DocType permission error.

## Known bugs and limits

- Rupee symbol shows in document preview for every currency. Fixed in a recent Raven update. Ask the user to update the app. [81146, fixed]
- Raven on Frappe v15 needed a CORS fix. Fixed in code: Raven PR 2329, merged to main. Customer must pull the latest commit. [81130, fixed upstream]
- Voice notes and native calling are not built. They are on the roadmap, tracked on the Raven GitHub. [79508, open]
- Old mobile app is deprecated. Use the PWA until the new app is out. [79856, by design for now]
- Push notifications not delivered through the Push Notification Relay. The ticket is marked resolved, but no cause is recorded. [81534, unknown]
- Raven needs Node 22.13 or above. [81913, by design]

## Hand off to a person

- Partner Raven account permission issues. These go to the Partnerships team and the Raven team. [84266]
- Feature requests, such as voice notes or calls. Point to the Raven GitHub and log the request for product.
- Site down after an update that migrate does not fix. [81120, 81622]
- Any change to a customer's roles or permissions on a site.
- Anything about billing, refunds or account access.

## Ask the user first

- Raven version and Frappe version (v15 or v16).
- Hosting: Frappe Cloud or self-hosted.
- Bench Node version.
- Did they just update Raven? Did migrate run after the update?
- Exact error text or the full traceback.
- Desk, PWA or old mobile app. Which browser or phone.
- Their role on the site, and the DocType named in any permission error.
- Which app is missing from the app list, and whether the install ran from the bench or from the site.
