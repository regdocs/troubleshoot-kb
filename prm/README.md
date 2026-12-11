---
title: "PRM (Partner Relationship Management)"
slug: "prm"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-06"
period_end: "2026-12-08"
ticket_count: 50
summary: "PRM is the partner side of Frappe Cloud. Frappe partners use it to see partner leads, manage their partner profile on the Frappe website, link certificates, and approve customers linked to their partner account. Most tickets are about certificates, partner listings, and access to the partner section"
---

# PRM (Partner Relationship Management)

PRM is the partner side of Frappe Cloud. Frappe partners use it to see partner leads, manage their partner profile on the Frappe website, link certificates, and approve customers linked to their partner account. Most tickets are about certificates, partner listings, and access to the partner section.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Tickets: 50 (counts from the digest).
- Breakdown: To Validate 17, Bug 9, Site Related 4, no type 4, Feature Request 3, Service Request 2, How to 2, Data Issue 2, and 1 each of Billing, Functional Query, Internal, Partner Customizations, Sales Query, Site Down, Subscription/Renewal.
- Status: 40 Closed, 8 Resolved, 1 Replied, 1 Open.

## Common problems

### 1. Certificates do not link, show, or count (8)

- Symptoms: a certificate is missing from the partner account. Linking gives an error. The certified-user count on the dashboard does not match the list.
- Likely cause:
  - Sync gap between the school app and the partner account. Staff fixed this in most cases [57067, 59671, 65713, 81006].
  - A permission bug on the school side kept an application out of its batch [56850, fixed].
  - Beginner-level certificates cannot be linked to a partnership [60758, by design].
  - No ERPNext certificate exists for the person, only the framework one [70989].
  - The certificate is already linked to another partner firm [77331].
- Fix or steps:
  1. Ask for the certificate name, its level, and the person it belongs to.
  2. If it is beginner level, say it cannot be linked. [60758]
  3. If the level is right, send it to the partnerships team to re-sync. Staff reply with "fixed" in these cases. [56850, 59671, 65713, verified]
  4. If another firm holds it, staff unlink it. Then retry the link. [77331, suggested]
- Escalate when: a valid certificate still does not link or count after staff re-sync.

### 2. Partner listing or profile shows old or wrong data (9)

- Symptoms: partner missing from the partners page. Wrong name. Old or missing address. Site count or experts count stuck. A section missing from the profile.
- Likely cause: the public listing is changed by staff, not by the partner. The site count is a range and updates weekly. A failed weekly job kept an old count [84276].
- Fix or steps:
  1. The assistant cannot edit the listing. Collect the exact new value (name, address, count) and send it to the partnerships team.
  2. For a stale count, ask staff to re-run the update job. [84276, verified]
  3. For names and addresses, staff update the listing. [57748, 67779, 72930, 72999, 74774, 75311, 81245, verified]
- Escalate when: the listing is still wrong after a staff update.

### 3. Partner code and customer approval (4)

- Symptoms: partner code submitted, but the Frappe Cloud account is not linked. Approval pending. An approved customer does not show under Partner Customers.
- Likely cause: linking needs approval from both the partner and Frappe [62682]. After submit, a message should appear to say the approval request was sent. If it does not, the request may not have gone out [76162].
- Fix or steps:
  1. Check the Partner Customers list in the Frappe Cloud dashboard.
  2. Ask whether a message appeared after submit.
  3. Make sure the partner has approved on their side and staff has approved on the Frappe side. [65401, 83656, verified]
- Escalate when: the partner has approved and the Frappe side is still pending, or the partner asks to unlink a code (declined by design, see below).

### 4. Partner tier, audit, and activation (5)

- Symptoms: partner says they meet a tier but still shows the lower one. Partner asks for proof of a tier. Partnership approved but not on the listing. "Become Active Partner" button missing.
- Likely cause: tier changes need an audit. Tiers do not come with a certificate [62457]. Activation shows on the listing after staff update [77433]. Missing button was fixed [72954].
- Fix or steps:
  1. Ask the partner to raise an audit request from the Audits tab in the Partnership section. [66654, 67172, suggested]
  2. For proof of tier, point to the partner listing on the Frappe website. [62457]
  3. For a missing button, log out and log in again, then retry. [72954, verified]
- Escalate when: an audit request has no answer, or activation is still missing from the listing.

### 5. Login, roles, and portal access (9)

- Symptoms: "User not found" at login. Blank screen after login. A team member cannot see the Partnership tab. Some users cannot reach a site. The portal is down. A second account has no partner access. The site is missing from the support ticket form.
- Likely cause:
  - The portal now logs in through Frappe Cloud [64134].
  - A missing partner role gives a blank screen [79324, verified].
  - The role has Partner Management switched off [80048].
  - Partnership is enabled on one login but not the other [77774].
  - The Admin role has the Bench resource but not the Site resource [61582, verified].
  - Old subscription records had missing links, so the dashboard failed to load [69696, verified].
- Fix or steps:
  1. Log in through Frappe Cloud, then open the Partnership tab.
  2. For roles, open the role permission page, General section, and turn on Partner Management. [80048]
  3. For the support form, add the site as a resource on the Admin role. [61582]
  4. Partner leads sit under Partnership, then Leads. Partners do not get the internal CRM. [84471]
- Escalate when: "User not found" happens on a valid Frappe Cloud login, or any change to site access is needed. Site access changes are for staff only. [65200]

### 6. Leads and notifications (6)

- Symptoms: Create Lead does nothing. Lead status will not update. No email when a lead is assigned. No notification option for the sales team. Leads show under an old account.
- Likely cause: these need a browser console error to reproduce. None was sent [60372, 73608]. One assignment email was missed [78885]. The sales notification option is not built [71759]. Leads were still linked to an old account email [82360, verified].
- Fix or steps:
  1. Ask for the browser console error, as text or a screenshot.
  2. For lead events, point to the webhook setup in the Frappe Cloud docs. [78885]
  3. For leads on an old account, staff move them to the current account. [82360]
- Escalate when: lead errors come with a traceback, or emails are missed more than once.

## Known bugs and limits

- Partner page site count is shown as a range and updates weekly. [84276, by design]
- Countries served section was removed from the partner profile. [78898, by design]
- Beginner-level certificates cannot be linked. [60758, by design]
- Unlinking a partner code was declined. The team does not want to lock in a customer. [62682, by design]
- Partner card text suggests partners can reach customer sites. They cannot. The wording change is tracked in Frappe Press GitHub issue 8025. [82365, open]
- Sales notification on new leads is not built. [71759, open]

## Hand off to a person

- Billing, refunds, or payment questions, such as a paid certification with no reply. [69628, 84618]
- Partnership transfer to a new company or new owner. [73897]
- Security or compliance reports, such as a VAPT report. Never send one from the assistant. [60803]
- Website content: success stories, unpublishing a customer story, listing text. [78478, 83725]
- Partner registration and certification review. [74658]
- Sales questions about a customer. Point to the Contact Us form. [67110]
- Requests to unlink a partner code, move leads, or change ERPNext code (point to GitHub). [73851]
- Any access change on a customer account or site.

## Ask the user first

- Partner tier, and whether the partner is active or pending.
- Which part: listing, lead, certificate, approval, or login. Exact error text, or what appeared after submit.
- Which Frappe Cloud login they use. Ask for it, but do not store it.
- Certificate name and level, and who it belongs to.
- Whether the Partnership tab shows, and which role the user has.
