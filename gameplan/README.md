---
title: "Gameplan"
slug: "gameplan"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-30"
period_end: "2026-11-19"
ticket_count: 13
summary: "Gameplan is a project and task app for Frappe. Teams use it for discussions, pages, and tasks. It is installed on a bench first, then on a site. Newer releases put Tasks and Pages behind a switch in Settings."
---

# Gameplan

Gameplan is a project and task app for Frappe. Teams use it for discussions, pages, and tasks. It is installed on a bench first, then on a site. Newer releases put Tasks and Pages behind a switch in Settings.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Tickets: 13 (counts from the digest).
- Breakdown: To Validate 7, Bug 4, Deploy issues 2.
- Status: 10 Closed, 3 Replied.

## Common problems

### Install, deploy, or open the app (6)

- Symptoms: Gameplan is on the bench but not on the site. The install looks fine but the user cannot find the app. A deploy fails its validation step. A build error mentions a frappe-ui export. The user does not know the app's address.
- Likely cause: Gameplan opens at its own path on the site [67206]. A temporary cache issue cleared after log out and log in [64965]. Deploy errors have no recorded cause [69579]. The last deploy passed on retry [69250].
- Fix or steps:
  1. Open Gameplan at the site path "/g". [67206, suggested]
  2. Log out and log back in. [64965, reply says resolved]
  3. Retry the deploy once. If it fails again, ask for the deploy log before you guess.
- Escalate when: the deploy keeps failing, the frappe-ui build error comes back, or an install on an existing site fails [59585, no reply].

### Tasks and Pages missing after an update (2)

- Symptoms: after an update, Tasks and Pages do not show. Only Discussions can be created. The data is still in the database.
- Likely cause: newer Gameplan releases keep Tasks and Pages behind a switch. The switch is off after an update [82912, 83126].
- Fix or steps:
  1. Update Gameplan to v0.1.51 or later.
  2. Go to Settings, then General. Turn on Tasks and Pages.
  3. The reply says the switch stays in every release until about February 2027. [82912, verified: the customer confirmed it works.]
- Escalate when: Tasks and Pages stay hidden after the switch is on, or any data looks missing.

### Cannot delete a Discussion or Page, or error log spam (3)

- Symptoms: no delete option on a Discussion or Page. The Error Log fills with Gameplan tracebacks.
- Likely cause: both bugs are fixed in the latest Gameplan. The fix needs Frappe v16 and the Gameplan develop branch, not main [58791, 73373].
- Fix or steps:
  1. Check the Frappe version and the Gameplan branch.
  2. If on Frappe v15 or on the main branch, the fix needs an upgrade. Plan it with a person. [suggested]
  3. Check the user has the Gameplan Admin role if the delete option is still missing. [58791]
- Escalate when: the upgrade to v16 or the branch change is needed on a live site. Ask a person to plan it.

## Known bugs and limits

- Discussion and Page delete, and error log spam: fixed in the latest Gameplan. Needs Frappe v16 and the develop branch. [58791, 73373, fixed upstream]
- Email notifications: Gameplan sends in-app notifications for @mentions, @everyone, quotes, and reactions. Replies and task assignments notify no one. There is no email per event. The only email is a weekly digest. Each user turns it on under Settings, then Notifications. It is off by default, and it needs an outgoing email account. [82284, by design]
- No current user guide. Community help is on the Gameplan GitHub issues, and some talks by the developers. [66072, open]

## Hand off to a person

- Upgrades to Frappe v16 or a branch change on a live site. [58791, 73373]
- Deploy failures that repeat after a retry. [69579]
- Adding Gameplan to an existing site, if the install does not complete. [59585]
- Data missing after an update, if the Tasks and Pages switch does not bring it back.
- A customer asks to roll back or freeze a version. The current answer is no rollback needed. [83126]
- Requests for training or a user guide.

## Ask the user first

- Gameplan version (from the app list) and Frappe version (v15 or v16).
- Gameplan branch: main or develop.
- Did they just update? What version was before and after?
- Does Settings, then General, show the Tasks and Pages switch?
- Exact error text, deploy log link, or the traceback in the Error Log.
- Hosting: Frappe Cloud or self-hosted.
- The user's role on the site, for example whether they have Gameplan Admin.
