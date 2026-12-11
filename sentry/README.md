---
title: "Sentry alert tickets"
slug: "sentry"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-01"
period_end: "2026-09-23"
ticket_count: 47
summary: "Sentry is the error tracking tool behind these tickets. When the same error happens 10 or more times and affects several users, the support system opens a ticket. Its title starts with \"[Sentry]\" and it carries the error text only. The ticket has no stack trace, no steps, and no reply. These are not"
---

# Sentry alert tickets

Sentry is the error tracking tool behind these tickets. When the same error happens 10 or more times and affects several users, the support system opens a ticket. Its title starts with "[Sentry]" and it carries the error text only. The ticket has no stack trace, no steps, and no reply. These are not sales or account requests. The one exception is a near-empty ticket, typed Invalid.

## Scope

- Period: 2026-01-01 to 2026-09-23 (the digest covers 2026-01-01 to 2026-12-11, but no tickets fall after 2026-09-23).
- Tickets: 47 (counts from the digest).
- Breakdown: Sentry Alert 46, Invalid 1.
- Status: 47 Closed.
- The 46 alerts were all opened between 2026-01-01 and 2026-01-22.

## Common problems

### Browser error: "Cannot read properties of undefined" (40)

- Symptoms: the ticket title reads "[Sentry] TypeError: Cannot read properties of undefined (reading 'x')". The field names are item-level and accounting fields, such as item_code, parent, qty, batch_no, serial_no, uom, discount_amount, account, and particulars.
- Likely cause: not confirmed. The field names suggest a browser script in an ERPNext document form or child table reads a row or value before it has loaded. Treat this as a guess.
- Fix or steps: none recorded. The ticket text says to mark it resolved, or to ignore it if it seems harmless. The assistant must not tell a customer to ignore it.
  1. Ask the user for the page, the steps they took, and the error text they see.
  2. Pass those steps to engineering with the ticket. Do not offer a fix.
- Escalate when: always. Each one needs a person who can read the Sentry event.

### Other browser errors (4 JavaScript, 1 null read)

- Symptoms: "Cannot read properties of null (reading 'cssRules')", a missing "frm.trigger" function, a page button API that is not a function, and reads of getBoundingClientRect or this.doc.
- Likely cause: not confirmed. These point to UI code that runs before the page or form is ready.
- Fix or steps: same as above. Collect the page and steps, then pass them to engineering.
- Escalate when: always.

### Server-side Python errors (2)

- Symptoms: "'str' object has no attribute 'items'" and "'dict' object has no attribute 'lower'".
- Likely cause: not confirmed. A request sent a value of the wrong type.
- Fix or steps: none recorded. Collect the page and the action that triggered it.
- Escalate when: always.

### Invalid ticket (1)

- Symptoms: a ticket with a one-word subject and an empty template.
- Fix or steps: ask the user what they were doing and what went wrong. The reply on this ticket asked the user to explain their query and say whether they use ERPNext or another app.

## Known bugs and limits

- No Sentry alert in the digest has a recorded fix. All 46 are Closed with no reply, and no reason is given. Status: unknown.
- The digest does not name the app or version for any alert. The title alone is not enough to find the cause.
- Alerts only fire after 10 or more occurrences. A single occurrence does not create a ticket, so a user's problem may have no ticket.

## Hand off to a person

- Every Sentry alert. Engineering owns the fix.
- A user who reports a page error that matches one of these titles. Collect the steps, then hand off.
- Any request to mark an alert ignored or resolved. That is a staff decision.

## Ask the user first

- Page or document type where the error appears, and the steps they took.
- The exact error text shown on the screen, or in the browser console.
- Whether the error shows on screen, or only in the Error Log.
- Frappe and ERPNext version, and the browser they use.
- Date and time of the last occurrence.
- Whether it happens every time or only for some records.
