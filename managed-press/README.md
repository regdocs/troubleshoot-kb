---
title: "Managed Press"
slug: "managed-press"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-02-04"
period_end: "2026-12-04"
ticket_count: 12
summary: "Managed Press was a Frappe Cloud offer. Frappe Cloud deployed and managed sites on a customer's own clusters. The offer is discontinued, so most new questions are about closing it out or moving sites."
---

# Managed Press

Managed Press was a Frappe Cloud offer. Frappe Cloud deployed and managed sites on a customer's own clusters. The offer is discontinued, so most new questions are about closing it out or moving sites.

## Scope

- Period covered: 2026-01-01 to 2026-12-11.
- Ticket count for this product: 12 (from the digest).
- Breakdown by ticket type (from the digest): Deploy issues 3, To Validate 3, Feature Request 1, Site Down 1, Duplicate 1, Sales Query 1, Functional Query 1, Site Related 1.
- Status (from the digest): Closed 11, Replied 1.
- The counts are approximate and the sample is small. Treat the steps below as suggestions unless marked Verified.

## Common problems

### Customer asks about the offer

About 3 tickets (59243, 74366, 74993). Titles: "Self-hosted server release", "Interested on Managed Press", "Guidance on installing Press on-premises".

Symptoms: A customer asks to buy the offer, to self-host, or to install Press on their own servers.

Likely cause: The offer was discontinued. A reply says all hybrid and managed offers were discontinued (74366, Verified in the reply). Another reply says there is no supported on-premises install (74993).

Fix or steps:
1. Tell the customer the offer is discontinued. Do not quote a price or promise a new plan.
2. Say an on-premises install is not a supported path. Point to the current Frappe Cloud plans.

Escalate when: the customer has existing sites on the offer and needs a move. Refs: 59243, 74366, 74993.

### Deployment gets stuck or fails

About 4 tickets (74252, 74313, 81753, 81780). Titles: "Deployment stuck", "Git connection issue in bench", "Migration failure: lock timeout".

Symptoms: A site update stays in the deploy step. A Git connection completes but the bench does not pick up the repo. A migrate fails with a lock timeout.

Likely cause: One reply points to an earlier linked ticket about a high-load condition. The text is cut off in the digest. The lock timeout cause and the Git case are not stated.

Fix or steps:
1. Check the deploy log for the first error line.
2. If a deploy or migrate is still running on the same bench, wait for it. Do not start a second one.
3. Send the error text to staff.

Escalate: Always. Staff need to read the bench state. Refs: 74252, 74313, 81753, 81780.

### Production site is slow or unresponsive

1 ticket (67675). Cause not stated. The reply was an automatic follow-up. Status: Unknown.

Steps: collect when the slowdown started, recent changes and any error text. Send it to staff. Do not restart servers from the chat. Escalate: Always.

### Site shows a deletion warning after payment

1 ticket (66037). No reply. Status: Unknown.

Steps: send to billing staff. Do not confirm or change the payment in chat. Ask for the payment date only, not card details. Escalate: Always.

### Metrics or worker settings are wrong

2 tickets (62722, 64513). One is a feature request (dedicated worker for a payroll process). The other shows false request counts in Insights. Cause not stated for either. Status: Unknown.

Steps: collect the metric name, the time range and the setting that changed. Send to staff. Escalate: Always.

### Site missing from the support form list

1 ticket (84280). A reply says the site was added to the supported list and asks the customer to check. Status: Suggested, not confirmed.

Steps: ask staff to add the site to the list, then ask the customer to refresh the site dropdown.

## Known bugs and limits

- The offer is discontinued. By design (74366, Verified in the reply).
- On-premises install of Press is not supported. By design (74993).
- Deploy stuck, lock timeouts and false metrics: cause Unknown.

## Hand off to a person

- Any sale, quote, or move from a managed setup. Send to the sales team.
- Billing and payment (66037).
- Production slowness or downtime (67675).
- Deploy and migrate failures (74252, 74313, 81753, 81780).
- Feature requests (62722).

## Ask the user first

- The site name, in private. Do not repeat it in a public reply.
- The exact error text from the deploy or migrate, and when it happened.
- Whether a deploy or migrate is still running on the bench.
- For billing: the payment date only, never card details.
- For metrics: the metric name, the time range, and what looked wrong.
