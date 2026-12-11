---
title: "Education"
slug: "education"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-02-02"
period_end: "2026-10-01"
ticket_count: 17
summary: "Education is the Frappe app for schools and colleges. It adds students, programs, courses, fees and instructors on top of ERPNext. Only a few support tickets reach us for it, and most of them are about version support, install errors, or setup problems with students and customers."
---

# Education

Education is the Frappe app for schools and colleges. It adds students, programs, courses, fees and instructors on top of ERPNext. Only a few support tickets reach us for it, and most of them are about version support, install errors, or setup problems with students and customers.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Tickets for this product: 17. These counts are from the digest and are approximate.
- By ticket type (digest): To Validate 4, Bug 3, Marketplace App 2, Functional Query 2, Sales Query 1, Unsupported Plan 1, Version Upgrade 1, Deploy issues 1, Feature Request 1, no type 1.
- By status (digest): Closed 16, Resolved 1.
- Busiest month: June 2026 (7 tickets). Most of them were install or setup questions.

## Common problems

### 1. Version support (3 tickets)

- **Symptoms:** The user wants the app on version 16, or asks when it will be ready. The user cannot install it on a version 16 site.
- **Likely cause:** The Education app supports version 15 only. There is no version 16 release and no date set. [#60369, #64369]
- **Fix or steps:**
  - Tell the user the app does not support version 16 yet. There is no timeline. (Verified. The reply says so.) [#60369]
  - For a version 15 site with a missing patch, the reply said to switch the app branch on the bench to a newer 15.x branch, and gave options for keeping the fees structure. [#70882] (Suggested. The reply gives the steps, but the outcome is not confirmed.)
- **Escalate when:** The user has a business need to move to version 16 now, or asks for a plan date. Pass to a person.

### 2. App install and deploy errors on Frappe Cloud (3 tickets)

- **Symptoms:** Install from the marketplace fails with an error. The user asks how to deploy the app to a new site.
- **Likely cause:** Not stated in the digest. The replies point to the install steps and do not show the error text. [#70349, #70354, #72011]
- **Fix or steps:**
  - Ask for the exact error text and a screenshot. Ask which version the site runs.
  - Send the install steps for the matching branch. [#70354] (Suggested.)
  - If the site runs the wrong app branch, the reply in #70882 points to a branch change. (Suggested.)
- **Escalate when:** The install still fails after the steps, or the site is on Frappe Cloud and the error is in the platform. Pass to Frappe Cloud support.

### 3. Students, customers, fees and instructors setup (8 tickets)

- **Symptoms:** Students not linked to customers, no Student Customer Group, an error on "Get Students" in the Program Enrollment Tool, fees not created, sales orders shown instead of sales invoices, courses not assigned to instructors, or a payment-mode prompt when adding the module.
- **Likely cause:** The digest does not give a cause for most of these. The Student Customer Group patch was added in a later 15.x release and did not run on an older install. [#70726, #70882]
- **Fix or steps:**
  - Ask for the app branch and version, and the exact doc and step where the error shows.
  - For the missing Student Customer Group, move the app to a branch that has the patch. [#70882] (Suggested.)
  - Name sync between student and customer cannot be turned off. This is a feature request. [#79620] (Unknown fix.)
  - For the rest, the digest shows only follow-up messages with no answer. Treat them as Unknown, and ask the user for steps to reproduce. [#60565, #62335, #66773, #69597, #72773, #72829]
- **Escalate when:** Any data link between student and customer is broken, or the user needs a fix to the data. Pass to a person.

### 4. Bugs that belong on the Education GitHub repo (2 tickets)

- **Symptoms:** A doc or form in the app fails, for example an assessment group cannot be created.
- **Likely cause:** A code bug in the app.
- **Fix or steps:** Ask the user to open an issue on the Education GitHub repository with the steps and the error. The reply on #70738 sent the user there. (Suggested. The ticket is marked Resolved, but the reply does not say a fix shipped.)
- **Escalate when:** The bug blocks a school's term or data. Pass to a person.

### 5. Partner and sales questions (1 ticket)

- **Symptoms:** The user asks how to become a partner, or asks about a sales plan.
- **Likely cause:** Not a support issue.
- **Fix or steps:** Pass to the sales team. [#79725]
- **Escalate when:** Always. Do not answer partner or price questions.

## Known bugs and limits

- **No version 16 support.** Open. No timeline. [#60369, #64369]
- **Student Customer Group missing on an old 15.x install.** Fixed in a later branch. The reply gives the steps. [#70726, #70882]
- **Assessment group creation fails.** Resolved by routing the bug to the GitHub repository. [#70738]
- **Student to customer name sync cannot be disabled.** Feature request. No fix in the digest. [#79620]
- **Students unlinked from customers after a change.** Unknown. No answer in the digest. [#66773]
- **Program Enrollment Tool error and instructor allocation.** Unknown. No answer in the digest. [#60565, #72829]

## Hand off to a person

- Version 16 plans or dates for the app.
- Data changes: linking or unlinking students and customers, and fixing records by hand.
- Bugs that block a school's term or payment.
- Install failures that point to the Frappe Cloud platform.
- Feature requests (for example, switching off name sync).
- Partner, sales and pricing requests. Example: [#79725].

## Ask the user first

- The Frappe and ERPNext version on the site (version 15 or 16).
- The Education app branch and version on the bench. Whether the site is on Frappe Cloud or self-hosted.
- The exact error text and a screenshot.
- The doc and the step where the error shows (for example, Program Enrollment, Fees, or Customer).
- Steps to reproduce the problem.
