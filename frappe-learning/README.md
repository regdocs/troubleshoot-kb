---
title: "Frappe Learning"
slug: "frappe-learning"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-02"
period_end: "2026-12-09"
ticket_count: 135
summary: "Frappe Learning (also called LMS) is the learning app for courses, lessons, quizzes, certificates, batches, and student enrolments. It runs on Frappe Framework. Many tickets come from app updates that fail on Frappe Cloud, and from SCORM packages."
---

# Frappe Learning

Frappe Learning (also called LMS) is the learning app for courses, lessons, quizzes, certificates, batches, and student enrolments. It runs on Frappe Framework. Many tickets come from app updates that fail on Frappe Cloud, and from SCORM packages.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Tickets for this product: 135 (count from the digest).
- By type: Bug 47, To Validate 32, Deploy issues 9, Functional Query 7, How to 6, Customization 5, Site Related 3, Non Replicable 3, Version Upgrade 2, UI/UX 2, Site Down 2, Server Down 2, Sales Query 2, Internal 2, User Issue 1, System Down 1, Subscription/Renewal 1, Service Request 1, Invalid 1, FS Evaluations 1, Feature Request 1, FC Invoice/Billing 1, Error Report 1, Data Issue 1, no type 1.
- By status: Closed 67, Resolved 62, Replied 2, Open 2, Awaiting Approval 2.
- Cluster counts are approximate (keyword matches; clusters overlap).
- "Verified" means an agent reply says the step worked. Otherwise the fix is "Suggested".

## Common problems

### 1. Update, deploy, or install fails (about 20 tickets)

Symptoms: The bench update fails. Errors include a Node incompatibility, "Required frappe-dependency 'payments' not found", a failed "Install Apps" step, "assets have failed to build", a missing pkg_resources module during migrate, or a failed "Prepare Deployment" step.

Likely cause: Learning needs a newer Node, the Payments app, or a Frappe Framework version that matches. A bench on the develop branch gets nightly updates, and one can break a deploy for a day (#78505).

Fix or steps:
- Update the Learning app on the bench group to the latest release, then deploy again (#67199, #67401, #74261). Suggested.
- For a Node error, set a supported Node version on the bench (#67094, #57989). Suggested.
- A missing Payments dependency and an assets build failure were both fixed in releases. The agent asked the user to update the site (#83036, #81309). Suggested.
- Do not skip failing patches unless support asks. One reply suggested this option (#73919).

Escalate when: The deploy still fails after the update, a migrate step fails on a missing module (#82939), or the bench is on the develop branch.

### 2. Site down or login errors after an install or update (about 12 tickets)

Symptoms: The login page shows Server Error 500 with a template error. The admin desk times out (504). The site redirects to the Frappe Cloud page. Users see Internal Server Error right after an app install or uninstall.

Likely cause: Learning and Frappe Framework versions do not match (#77176, #77183). A bad install or uninstall broke the site (#74739, fixed in a later version).

Fix or steps:
- Check that the Learning and Frappe Framework versions match. Update Learning to the latest version (#77176, #77183). Suggested.
- If the site broke right after an install or uninstall, get the time of the change and the exact error text, then update. Suggested.
- If only the admin desk times out, check the site status first. The agent could not reproduce one such case (#57953). Unknown.

Escalate when: The site is down for all users. Treat it as urgent and send it to a person at once.

### 3. SCORM packages (about 12 tickets)

Symptoms: SCORM upload fails with error 413 or an import error. Progress stays at 20, 30, or 40 percent. A chapter is blank after the learner returns. "Continue Learning" goes back to a finished chapter. A lesson gives a 417 error after a refresh.

Likely cause: Progress counts only when the package reaches its end and sets the completion status (#56750). Blank screen and resume bugs were fixed in later releases (#63565, #63572, #72125). A size limit blocks large packages (#84583, open).

Fix or steps:
- Ask the learner to finish the whole SCORM module, up to its last screen, before you check progress (#56750). Suggested.
- Update the app for the blank screen, resume, and 417 bugs. Suggested.
- For uploads over the size limit, raise the maximum file size in System Settings (#56754). Suggested.
- Ask for the authoring tool and its version when a package does not play.

Escalate when: Upload still fails with 413 after the size change (#84583 is open), or progress data is missing in the database.

### 4. Quiz, lesson completion, progress, and certificates (about 15 tickets)

Symptoms: A quiz cannot be submitted at 100 percent (403). Progress goes above 100 percent. No certificate is issued after completion. A lesson is not marked complete. A quiz shows the wrong result. A quiz fails on a phone with "Tracking can only be done for self".

Likely cause: Progress-tracking bugs, fixed in later releases (#59740, #68346, #69489). An admin or staff user is not tracked as a learner (#64975). A learner who signs in through an email link can be tied to another user (#83545).

Fix or steps:
- Update the app. The quiz 100 percent fix is in v2.45.2 or later (#59740). Suggested.
- Test progress with a student account, not an admin account (#64975). Suggested.
- For the phone quiz error, the learner should sign in with the normal password login, not the email link (#83545). Suggested.
- For a missing certificate, check that the enrolment is complete and the certificate record exists. Ask for the enrolment name. Suggested.

Escalate when: Certificate or progress data is wrong on a live site. A person must correct the records.

### 5. Uploads, media, and lesson content (about 15 tickets)

Symptoms: A video or PDF upload fails. Students see "You do not have permission" on a PDF. A logo or course image is broken. A brand logo is saved as a private file. An embedded video does not play.

Likely cause: The maximum upload size is too small (#56754). A PDF was private, so students could not open it (#74629, fixed). A brand logo was saved as private (#76918). Embed problems come from the lesson HTML or iframe settings (#57066, #57171).

Fix or steps:
- For files over the size limit, raise the maximum file size in System Settings (#56754). Suggested.
- For PDF permission errors, update the app. The fix is in a later release (#74629, resolved).
- For a brand logo saved as private, update the app (#76918). Suggested.
- For embeds, ask for the embed code and where it sits. Unknown.

Escalate when: An upload fails under the size limit, or files go missing after a storage change.

### 6. Enrolments, batches, students, and webhooks (about 10 tickets)

Symptoms: An enrolment does not update after a student joins a batch. Webhooks on enrolment stop firing. A batch page is slow to open. A student list import fails.

Likely cause: A webhook regression in v2.55.0 stopped "On Update" webhooks on enrolment (#72372). A large batch page loads slowly (#76726).

Fix or steps:
- Update to a version after 2.55.0 for the webhook fix (#72372). Suggested.
- For a student import, ask for the file layout and the exact error text. Unknown.
- For self-hosted sites, product support covers Frappe Cloud sites only (#58040). By design.

Escalate when: Enrolment records are wrong on a live site.

### 7. Payments and checkout (about 8 tickets)

Symptoms: Checkout asks for a Source field even when a default is set. A zero-amount checkout still opens a payment page. Stripe tax is not applied to non-India courses. A course payment fails with no detail.

Likely cause: Checkout bugs, fixed in later releases (#61709, #63801). A payment field was made mandatory in an update, which broke enrolment (#56633). The Stripe tax cause is not clear in the digest (#67039).

Fix or steps:
- Update the app. Suggested for #61709 and #63801.
- For a payment that fails with no detail, ask for the gateway name and the error text. Check the gateway setup in Learning settings (#60658). Suggested.
- For Stripe tax, check the Stripe tax setting and the course country. Unknown.

Escalate when: A learner was charged but has no enrolment. That is a billing matter for a person.

### 8. Daily usage limit (about 5 tickets)

Symptoms: Learners see "Daily Usage Limit Reached". The site owner asks for the limit to be reset or for a paid reset.

Likely cause: The site hit the daily usage limit of its Frappe Cloud plan (#69567).

Fix or steps: Do not promise a reset. Explain that the limit is part of the plan, then hand off (#71689, #71809).

Escalate when: Always. Plans and billing go to a person.

### 9. Setup and how-to questions (about 10 tickets)

Symptoms: The user asks how to embed HTML, change navigation, add a sitemap, add Google Ads, edit course CSS, or add translation. No bug is shown.

Fix or steps: Answer from the Learning docs. Check the version first. Escalate if the steps fail on the current version.

### 10. Database full or write limit (about 3 tickets)

Symptoms: "Our DB is full" when little data was uploaded (#69367). A migration fails with a database write limit error (#74990).

Fix or steps: Check the database size. Do not change storage or restore data yourself.

Escalate when: Always. Hand off to a person.

## Known bugs and limits

- Self-hosted sites get no product warranty (#58040). By design.
- Daily usage limits depend on the plan (#69567). By design.
- Multiple Zoom hosts in concurrent live classes (#74502). Feature request, open.
- A conferencing provider needs a calendar set up (#66903). Setup requirement.
- Edit and delete of lessons was fixed in v2.58.1 (#72583). Fixed.
- SCORM upload size limit (#84583). Open.
- Quiz Next button on an iPad could not be reproduced (#58608). Non-replicable.

## Hand off to a person

- Billing, payment disputes, plan changes, and daily-limit resets (#71689, #71809).
- Account access, login changes, and password resets.
- Data recovery, database restore, and database size (#69367, #74990).
- Security reports.
- Certificate or enrolment corrections on live data.
- Theme, CSS, and course design changes that need custom code.
- Feature requests, partnership enquiries (#81720), and support requests from self-hosted sites.

## Ask the user first

- Learning app version and Frappe Framework version.
- Frappe Cloud or self-hosted.
- The exact error text, copied in full.
- What changed: an update, an app install or uninstall, a settings change, or a new course.
- Who is affected: students, admins, or everyone.
- For UI problems: device, OS, and browser.
- For SCORM: the authoring tool, its version, and the package type (1.2 or 2004).
- For payments: the gateway name and the course country.
