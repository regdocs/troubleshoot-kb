---
title: "Frappe Helpdesk"
slug: "frappe-helpdesk"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-03"
period_end: "2026-12-10"
ticket_count: 359
summary: "Frappe Helpdesk is a ticket app built on the Frappe Framework. It takes tickets from email, lets agents reply from the desk, and tracks SLA timers. It also has assignment rules, a customer portal and a Manager role. Customers raise tickets in the portal or by email, and agents work them in the Helpd"
---

# Frappe Helpdesk

Frappe Helpdesk is a ticket app built on the Frappe Framework. It takes tickets from email, lets agents reply from the desk, and tracks SLA timers. It also has assignment rules, a customer portal and a Manager role. Customers raise tickets in the portal or by email, and agents work them in the Helpdesk desk.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Tickets for this product: 359 (from the digest).
- Ticket types (from the digest): To Validate 113, Bug 83, Feature Request 28, Customization 20, no type 18, Functional Query 16, Invalid 14, Deploy issues 13, How to 12, Internal 6, UI/UX 5, Site Related 4, Site Down 4, Performance 4, Non Replicable 4, Data Issue 4, Version Upgrade 3, Subscription/Renewal 2, and 1 each for User Issue, Service Request, Server Down, Sentry Alert, FC Invoice/Billing and Billing.
- Status (from the digest): Closed 329, Resolved 15, Replied 14, Open 1.
- Counts are approximate. They come from the digest, not from the source system. A ticket can match more than one cluster below.
- About 40 tickets are test tickets or "ignore" tickets. Treat them as noise.

## Common problems

Each cluster lists the symptoms, the likely cause, the steps from the replies, and when to hand off. Ticket numbers are digest ticket names. "Suggested" means a reply gave the step but the digest does not show that it worked. "Verified" means a reply said it worked. "Unknown" means the digest has no outcome.

### Outbound email and notifications not delivered

- Symptoms: An agent reply does not reach the customer. Some recipients get it and others do not. The email comes from a personal mailbox. Emails land in the spam folder. Replies arrive as separate threads. Agents do not get notification emails.
- Likely cause: The sending account is not set as the default outgoing account. Or the mail server of the customer filters the mail. Thread splitting was a bug that was fixed in v1.30.0.
- Fix or steps:
  - Open the email account in the Email Account list, tick "Default Outgoing" and save. Replies then use this address for all agents. [78703, Verified]
  - Ask the customer to check the spam folder. [73779, Suggested]
  - For a custom SMTP login that is not an email address, use Email Account, New, Custom. [66576, Suggested]
  - For separate threads on older versions, update Helpdesk to v1.30.0 or later. [74385, Suggested]
  - For replies that never reach the mailbox, one reply found the Email Delivery Service app was the cause and said to uninstall it. The ticket is marked Resolved, but the digest does not show a customer confirmation. [75281, Suggested]
- Escalate when: Mail is still missing after the account settings are checked, or emails go to the wrong customer. Wrong-recipient cases [79297] need a person at once.

### Visibility: agents, managers and team members cannot see tickets

- Symptoms: An agent cannot see tickets that a colleague raised. A Manager sees only part of the tickets. A customer does not see their own tickets in the portal. A new team member sees an empty list.
- Likely cause: Ticket access depends on Teams and the "Restrict ticket by teams" setting. Manager access depends on the team setup.
- Fix or steps:
  - To let managers see all tickets, turn on "Restrict ticket by teams" in settings. Make a team called Admin with the managers in it. Then turn on "Access all team tickets". [76707, Suggested]
  - A user marked as a Manager on the account can see all tickets. [78340, Suggested]
  - Check how the portal user was invited. One user was invited from a contact, which changes how they log in. [60066, Suggested]
  - An upgrade to v1.28.1 broke agent visibility. A later reply said it was fixed and a permanent fix was in progress. [75816, 83885, Suggested]
- Escalate when: The visibility problem starts after an upgrade and the steps above do not help. Also escalate when the user asks for a change in data access for a whole org.

### Deploy, install, upgrade and build failures

- Symptoms: Helpdesk install or update fails in the build step. Migrate fails. The site is not reachable after a move. The version selector does not offer v15 or v16. A build error shows "No space left on device" or a dependency error.
- Likely cause: The Node.js version is too old for a Helpdesk dependency. The framework and Helpdesk are on different version branches. The build worker is out of disk. A custom app conflicts with Helpdesk.
- Fix or steps:
  - For Node.js errors, upgrade the Node version of the bench. [74062, Suggested]
  - Use the same version branch for the framework and Helpdesk. One ticket had v15 and main side by side. [84259, Suggested]
  - Update Helpdesk to the latest version when a dependency error appears. [80723, Suggested]
  - Installing Helpdesk on an existing Frappe Cloud site is not possible yet. [79162, Limit]
- Escalate when: The build fails on Frappe Cloud build workers (disk space or worker errors), when a site is not reachable after a migration, or when a deploy stays stuck. These need a person with access to the bench. Do not ask the user to run commands on servers.

### Inbound email not pulled or not creating tickets

- Symptoms: Customer emails do not become tickets. Tickets come in late. The same email creates two tickets. A new email account is not picked up. Replies are not pulled in.
- Likely cause: The Email Account is not set up for ticket creation. Or the account type is not supported. Helpdesk pulls mail on a schedule. The customer in one ticket said this took about 10 minutes. Vendor auto-replies with the header Auto-Submitted are rejected as unhandled. A custom server script that also pulls mail can create duplicates.
- Fix or steps:
  - Check the Email Account settings. Mail is pulled through POP-style access. IMAP and SMTP were not a built-in option at the time of these tickets. [56671, Limit]
  - Add a custom email address in the Email Account doctype. Add a custom domain if needed. [57399, Suggested]
  - Look for custom server scripts that pull mail. Remove or disable them if they run at the same time. [84474, Suggested, status Open]
  - After a large backlog, mail can take a long time to arrive while old mail is imported in batches. The reply said this should not happen again. [84456, Suggested]
  - Emails from ticket systems with the header Auto-Submitted are dropped. A feature for this is planned. [83876, Limit]
- Escalate when: The account is connected but no new tickets appear. Also escalate for duplicate tickets, for late mail on a large site, and for email delivery errors.

### Permission errors and login problems

- Symptoms: "You are not permitted to access this resource" when a user opens or creates a ticket. A user cannot log in to the portal through the email link. A new sign-up does not finish. An admin gets a permission error.
- Likely cause: The user's roles do not match the ticket form. Every user has the "All" role by default, and a custom role does not remove it. A custom role can hide the Helpdesk icon.
- Fix or steps:
  - Check the user's roles. Every user has the "All" role by default. [64847, Suggested]
  - For a role that should raise tickets but not be an agent, check the module and icon visibility for that role. A user who is not an agent is sent to the ticket portal. [83501, Suggested]
  - For a contact who cannot log in by email link, check how the user was invited. [60066, Suggested]
  - Ask which user the person is logged in as. The support team asked for this on several tickets. [73842, Suggested]
- Escalate when: The user is an admin and still gets the error, or sign-in fails for several users at once. Account access changes are a hand-off (see below).

### Page errors, lag and stale views

- Symptoms: The ticket page shows an error or a blank screen. The page is slow after a status or field change. An open ticket does not show a new comment until a reload. A reply is posted twice. An @mention does not notify.
- Likely cause: A version mismatch between the frontend and the framework, or a stale browser cache. The real-time update does not always reach the open view. A custom filter on the Ticket Owner field can break the new-ticket form.
- Fix or steps:
  - Clear the browser cache and reload. Then check that Helpdesk and the framework are on matching, current versions. This is a general step, not from a ticket reply.
  - If the new ticket form fails on a filter, clear the filter on the Ticket Owner field in HD Ticket Customize. [74524, Suggested]
  - A 500 error on the ticket page was fixed by a framework update. The reply said the issue was resolved. [66971, Verified]
  - Duplicate replies were not reproduced by the support team. Ask for a new ticket with the steps if it happens again. [74531, Unknown]
  - Mentions and private comments were reported on v1.28.0. Update to the latest version. [80560, Suggested]
- Escalate when: A 500 error or a blank page appears for all users.

### Assignment rules and round robin

- Symptoms: Tickets go to the same agent back to back. The "Restrict agent assignment to selected Team" setting does not stop agents from other teams. A rule does not fire for the expected emails.
- Likely cause: Round robin depends on the rule and on any other code that assigns tickets. A custom script can assign a ticket after the rule has run.
- Fix or steps:
  - Check the Assignment Rule conditions and the Support Rotation child table. [69235, Unknown]
  - Check for a custom script that also assigns. The support team closed one round-robin ticket because the remaining change was in the customer's script. [79532, Suggested]
  - The team restriction setting did not filter assignments at the time of the ticket. [77168, Unknown]
- Escalate when: Round robin still fails after the rule and scripts are checked, or the restriction setting does not work.

### Attachments and inline images

- Symptoms: Customers cannot open files that an agent uploaded. Pasted images are broken in the email. Google Drive links vanish when a reply is sent. A file upload gives no feedback.
- Likely cause: Files on a ticket that an agent raised for a customer get different permissions. Inline images pasted in the editor are stored as private files.
- Fix or steps:
  - The reply said files on an agent-raised ticket follow different permissions. The digest does not show a fix. [59086, Unknown]
  - A fix for inline images applies to new tickets and replies only. Old tickets cannot be fixed. [81435, Limit]
  - Google Drive link stripping was reported as urgent. The reply said a fix would come in the next weeks. [75814, Unknown]
- Escalate when: Files are missing from the site after upload, or a customer cannot see files on a new ticket.

### SLA timers and time metrics

- Symptoms: The SLA badge says Failed for a ticket that was answered on time. The default SLA is not used for new tickets. Resolution time is different from the expected time. First reply time counts a lunch break.
- Likely cause: A timezone mismatch between the browser and the site can show a wrong badge. Hold time is not counted in resolution time. Working hours and holidays change the result.
- Fix or steps:
  - Update the site and the framework. The reply said this fixes the status display. [79323, Suggested]
  - Resolution time on a ticket that was on hold counts only working hours. The support team checked the test tickets and the time was correct. [77684, Verified]
  - Check that the default SLA is active and set as default. A bug that skipped the default SLA was raised as a PR. [73165, Suggested]
  - Lunch breaks are not removed from first reply time by default. [81253, Limit]
  - A proactive SLA alert can be built with a server script on a schedule. [60104, Suggested]
- Escalate when: The SLA is set correctly and the ticket still shows the wrong status after an update.

### Dashboard and reports

- Symptoms: The dashboard does not load. A custom date range does not work. The Ticket Summary report shows an error. Analytics shows no data.
- Likely cause: Bugs in the dashboard or report code. Several were fixed in later releases.
- Fix or steps:
  - Update Helpdesk to the latest release. Replies said the fixes for the summary report and the custom date range were coming in the next release. [57082, 60880, Suggested]
- Escalate when: The report still errors on the latest version, or the data is missing.

### Customization requests

- Symptoms: Users ask to add or hide fields, change labels, change the ticket form, change the landing page, change the portal login, or add a multi-level approval flow.
- Likely cause: Most of these are product customizations. Some are done with the HD Ticket template. Others need code.
- Fix or steps:
  - To add custom fields to the ticket form, use the HD Ticket template. The web form does not show on the portal. [59136, Verified]
  - Custom field validations and child tables did not work for one customer. The digest does not show a fix. [61119, Unknown]
  - Login options on the portal could not be changed. The digest has no reply. [62310, Unknown]
  - Custom landing redirects broke after an update. Ask the customer to test on a site without custom apps. [71863, Unknown]
- Escalate when: The request needs new code, a new app, or a new feature. Feature requests go to a person (see the hand-off list).

### Billing and plan changes

- Symptoms: A card was added but the plan still shows trial. A customer asks to upgrade or downgrade. A payment failed.
- Likely cause: Billing is handled on the Frappe Cloud side, not in Helpdesk.
- Fix or steps: None for the assistant. See the hand-off list.
- Escalate when: Always. Billing is a hand-off.

## Known bugs and limits

- Email account setup: IMAP and SMTP are not a built-in option. Mail is pulled through POP-style access. Status: by design at the time. [56671, 57399]
- Replying to a ticket by email to add a comment is not supported. Status: not available at the time. [58866]
- Feedback email is sent only for tickets created by email, not for tickets created in the portal. Status: by design. [56697]
- Time zone display on ticket times. Status: open, planned at the time. [56749]
- Emails with the Auto-Submitted header are dropped. Status: open, feature planned. [83876]
- Default SLA not applied to new tickets. Status: fix raised as a PR. [73165]
- SLA pause on certain statuses is not available. Status: not available; the reply is unclear. [74505]
- Lunch break is not removed from first reply time. Status: by design. [81253]
- Hold time and resolution time: hold time is not counted in the resolution time. Status: by design. [77684]
- Installing Helpdesk on an existing Frappe Cloud site is not possible. Status: not available yet. [79162]
- Old inline images cannot be fixed. New ones are fixed. Status: fixed for new tickets only. [81435]
- Duplicate tickets from the same message ID. Cause found on one site: a custom server script that pulls mail every 2 minutes. Status: open. [84474]
- A shorter email pull interval was requested. The digest has no outcome. Status: unknown. [84460]
- Ticket status "Awaiting Response" is the same as "Replied" for the customer. Status: by design. [84817]
- Manager view of all tickets regressed in v1.28.1. Status: fixed, with a permanent fix in progress. [75816, 83885]
- Separate email threads for agent replies. Status: fixed in v1.30.0. [74385]
- Custom date range on the dashboard. Status: fixed in a later release. [60880]
- Summary report error. Status: fixed in a later release. [57082]
- Private comment tagging on v1.28.0. Status: update to a newer release. [80560]
- Merge ticket wording is confusing. Status: fix in a PR. [84379]
- Downgrade to an older Helpdesk version after an upgrade. Status: no reply in the digest. Unknown. [60932]

## Hand off to a person

The assistant must not handle these alone. Say that a person will follow up, and pass on the ticket details.

- Billing, plan changes, card or payment problems, refunds, and subscription downgrades. [67962, 77585, 73078, 62311]
- Account access: sign-up, login, password, changing the account email, adding or removing users on a Frappe Cloud account. [77713, 58664]
- Data recovery: restoring deleted tickets, contacts or customers, or recovering a site after a bad migration. [62273, 80910]
- Security reports and anything that looks like a breach. Do not discuss the details in chat.
- Feature requests and product change requests. Ask the user to open a GitHub issue if the team asks for one. [79393, 83876, 70893, 75225]
- Deploy and build failures on Frappe Cloud, including disk space and build worker errors. [75084, 74062]
- Site down, site not reachable, or 500 errors for all users. [84259, 66971]
- Custom code, custom apps, and server scripts. The assistant can point to the steps, but a person reviews the code. [84474, 77003]
- Email provider setup that needs DNS or SMTP changes on the customer side.
- Anything the assistant cannot reproduce or cannot find in the replies above.

## Ask the user first

Collect these facts before answering. Do not guess.

- The Helpdesk app version and the Frappe framework version. Also ask whether the bench is v15 or v16. [60107, 68257]
- Where the site is hosted: Frappe Cloud, a self-hosted server, or a managed setup.
- The exact error text, and a screenshot if it helps. For a page error, ask for the browser console error.
- Which user is affected, and which role that user has (agent, manager, customer, requester). Do not ask for personal details.
- What changed before the problem started: an update, a new agent, a new email account, a custom app, or a new server script.
- For email problems: the type of email account (POP, IMAP, or custom), whether the account is set as Default Outgoing, and whether the mail reaches the mailbox.
- For SLA problems: the SLA name, the working hours, the holiday list, and the ticket number.
- For assignment problems: the rule name, the team, and the ticket numbers that went to the same agent.
- For upgrades: the target version and the bench group, with no site names.
