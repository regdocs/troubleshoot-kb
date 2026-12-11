---
title: "Frappe School"
slug: "frappe-school"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-01"
period_end: "2026-12-10"
ticket_count: 495
summary: "Frappe School is the learning portal for Frappe products. It runs courses, live and recorded batches, assignments, quizzes, evaluations and certificates. It also takes payments for paid batches and certifications. Most support requests are about booking an evaluation, a certificate, an assignment th"
---

# Frappe School

Frappe School is the learning portal for Frappe products. It runs courses, live and recorded batches, assignments, quizzes, evaluations and certificates. It also takes payments for paid batches and certifications. Most support requests are about booking an evaluation, a certificate, an assignment that will not submit, or a payment that did not give access.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Tickets for this product: 495. These counts are from the digest and are approximate.
- By ticket type (digest): To Validate 279, How to 51, no type 43, Invalid 36, Billing 20, Site Related 14, FS Courses 14, Bug 10, FS Evaluations 5, FC Invoice/Billing 5, Sales Query 4, Duplicate 4, Functional Query 3, UI/UX 2, Service Request 2, Partner Customizations 1, Feature Request 1, Customization 1.
- Note: 279 tickets are "To Validate", which means they were never sorted into a type. Use the cluster counts below, not the type counts, to see what people ask about.
- By status (digest): Closed 384, Resolved 90, Replied 13, Open 8.
- Busiest months: February, March, April, and October to November.

## Common problems

Cluster counts are approximate. A ticket can match more than one cluster. The first cluster that fits is used for the count.

### 1. Evaluation booking, deadlines and reschedules (about 132 tickets)

- **Symptoms:** The "Schedule evaluation" button is missing. No slots show on the dates the user wants. The user cannot cancel or move a booked slot. The user says the deadline passed before they could book.
- **Likely cause:** A student can book an evaluation only after the batch prerequisites are met (see the "Escalate when" line for the rule). The batch page does not refresh on its own. Some slots were full or hidden. Some cancel and reschedule actions failed on the portal for a while in February. Deadlines were moved by staff for whole groups.
- **Fix or steps:**
  - Ask the user to refresh the batch page and open the batch dashboard. Staff replies said this shows the button or the new slots. [#60893, #61714, #63260] (Suggested. The replies say "refresh", and some say the slots now show, but none of them confirms the user's own case.)
  - Prerequisite rule: the student must have passed the first three assignments and submitted the final Day 4 assignment. [#66953] (Suggested, from the reply text.)
  - A booked slot can be cancelled and booked again from the portal. A rebooking was allowed in April. [#67102] (Suggested.)
  - Cancel-action bugs in February were fixed by staff. Ask the user to try the cancel again. [#61167, #61181] (Suggested. The replies say "fixed" but do not confirm it worked for the user.)
  - Deadline extensions are a staff decision. Staff extended deadlines several times in 2026 [#59514, #63701, #63839, #64012, #72528]. Do not promise an extension. Say the request goes to the team.
  - Earlier attempts that were cancelled do not count. A failed first attempt allows one more attempt under the current rule. [#81613] (Suggested. Check the current policy before you answer.)
- **Escalate when:** The button or slots still do not show after a refresh, the user says the portal errors, or the user asks for an extension, a rule exception, or a status change. See "Hand off to a person".

### 2. Certificate name, email, version, link and download (about 90 tickets)

- **Symptoms:** The name is wrong on the certificate. The certificate shows the old version (for example V15 when the user took V16). The certificate does not show in the profile. The download gives an error or the link does not open. A certificate cannot be linked to a company or partner profile.
- **Likely cause:**
  - The name on the certificate comes from the user's profile, not from the billing name. [#62480]
  - The certificate version is set by staff on the record. [#66622, #67618]
  - The download link broke for a while in March and again in October. [#62388, #80920, #81075]
  - Only the ERPNext certificate is shown on a partner profile. Other certificates are not. [#56964]
- **Fix or steps:**
  - Name: ask the user to check first name and last name on the profile, then refresh the certificate page. Staff can change the name on the certificate. [#62480, #62821] (Suggested.)
  - Version: staff update the version on the record and send a new PDF link. [#66622, #67618] (Suggested.)
  - Download error: a staff fix on 10 March was confirmed in the reply as working. [#62388] (Verified.) Other download fixes were reported as "fixed" but not confirmed. [#80920, #81075] (Suggested.)
  - Email change: staff can change the registered email on request. [#64636] (Suggested.)
  - Partner profile link: the user is told that moving a certificate to a personal ID may change the partner listing. Ask the user to confirm before you move it. [#61265] (Suggested.)
  - Link to a company portal: staff made a change and asked the user to refresh. [#76278] (Suggested.)
- **Escalate when:** The record must be changed by staff (name, email, version, transfer, partner listing), or the link still fails after a refresh. See "Hand off to a person".

### 3. Assignment stuck or rejected (about 54 primary matches, 88 in total)

- **Symptoms:** The portal shows "Check In Progress" for days. A submission is rejected with a message about script tags or Jinja. The user gets an email with the status "None". The user cannot resubmit. The site shows "Read-Only Mode". A plagiarism or similarity warning appears.
- **Likely cause:**
  - The automated checker was down for part of November 2026. Staff said it was fixed on 15 November. The "None" email was a side effect of that outage. [#82761, #82776] (Suggested.)
  - The assignment HTML extends the base web page template. The checker rejects the script tag this adds. [#61102]
  - The portal can show read-only mode while changes are being deployed. Staff asked the user to try again. [#81028]
  - The grader gave a wrong result on one Day 2 submission. Staff checked the code and said it was correct. [#76137]
  - The same file was sent from two accounts, or a colleague's work matches closely. Staff can delete the extra submission. [#58949, #66985]
  - Day 2 files must be made in a code editor with developer mode on, and only the files named on that day's page are needed. [#66823, #66939]
- **Fix or steps:**
  - Script tag rejection: remove any extension of the base web template. Keep a plain div with the styling. Use Jinja only. [#61102] (Suggested. The reply gives the fix. The ticket is marked Resolved.)
  - Read-only mode: ask the user to reload and try again. [#81028] (Suggested.)
  - Check In Progress: ask the user for a screenshot of the portal and of any email they got. Staff use these to look at the submission. [#81501, #81627] (Suggested.)
  - Resubmission for a demo video: attach the earlier demo video again and resubmit. [#62799] (Suggested.)
  - Large video upload: this is a known bug. Give the workaround in the reply on the ticket (compress the video or use another file, per the reply) and say a fix is in progress. [#84228] (Suggested.)
  - Plagiarism: if the same file was sent from two accounts, staff can delete the extra submission. If the score is high because a colleague's work matches, the user must redo the day. [#58949, #66985] (Suggested.)
- **Escalate when:** Check In Progress stays after the user sends screenshots, a plagiarism flag is disputed, a grader result looks wrong, or several users report the same stuck state at the same time. See "Hand off to a person".

### 4. Payment done but no enrollment or no access (about 31 tickets)

- **Symptoms:** The user paid and the batch does not show. The user sees "register now" again. The course is paid, but the evaluation option is hidden. A payment shows as failed, or the payment page stops at "loading payment system".
- **Likely cause:**
  - Auto-enrollment after payment failed (a technical glitch). The payment itself went through. [#63316, #62782]
  - The Razorpay transaction failed, so no enrollment was created. [#59465, #81751]
  - A certificate payment was not linked to the course enrollment, which hid the evaluation option. [#82057] (Fixed by staff.)
  - Some countries have payment gateway limits. This is a known limit of the gateway. [#81644, #82642]
- **Fix or steps:**
  - Ask for the payment ID and the date. Check the payment record and the batch enrollment. Do not ask for card details.
  - If the payment went through and there is no enrollment, staff can create the record by hand. Ask the user to refresh the batch page afterwards. [#63316, #62782] (Suggested. Staff said the record was created. Confirm with the user.)
  - If the transaction failed, tell the user the enrollment was not created. Do not say it will be created. [#59465] (Suggested.)
  - For payment-gateway limits, staff sent a payment link from another gateway in some cases. [#81644] (Suggested.) This is a staff decision.
- **Escalate when:** Money was taken but there is no access after a refresh. Any refund or re-charge is for billing. See "Hand off to a person".

### 5. Invoice, GST and tax invoice requests (about 36 tickets, plus billing ones)

- **Symptoms:** The user asks for an invoice or a tax invoice (GST) for a payment. The user wants the billing name or GST number changed after payment. The user asks for a bill for an employee.
- **Likely cause:** Staff issue a Sales Invoice after payment. If GST details were not given at registration, staff cannot update them later.
- **Fix or steps:**
  - Ask for the payment ID or the registered email. Staff reply with the Sales Invoice PDF. [#60067, #60853, #75832] (Suggested.)
  - If the GST details were not given at registration, say that staff cannot update the billing name or GST on the invoice, and pass the request to billing. [Oct 2026 billing-name change ticket] (Suggested.)
- **Escalate when:** Any billing name, GST, or invoice change after payment. Any refund. See "Hand off to a person".

### 6. Class links, recorded videos and quiz issues (about 17 primary matches)

- **Symptoms:** No Zoom link for a live class. The video shows a sign-in or "not a bot" prompt. The video is a black screen. A quiz attempt is lost. The user asks for downloadable videos.
- **Likely cause:**
  - Zoom links and class changes are posted in the batch Telegram group, not by email. [#82371] (Suggested.)
  - Recorded videos are hosted on a video site. The site asks some users to sign in. This is a third-party sign-in prompt, not a Frappe School fault. [#62589, #60866, #61221] (Suggested.)
  - A quiz can be retried only by staff, and a reset is a one-time exception. [#82343] (Suggested.)
  - Quiz progress errors happened in February and were fixed. Staff said progress would count. [#60604] (Suggested.)
- **Fix or steps:**
  - Zoom: send the user to the batch Telegram group for the link and for class changes. [#82371] (Suggested.)
  - Video: ask the user to sign in to the video site in the same browser, then try again. Or ask them to try a private window or a different browser. [#62112, #62589] (Suggested.)
  - Quiz retry: this needs a staff reset. Log it for the team. [#82343]
  - Downloadable videos: not offered. Videos are on the public video channel. [#83436] (By design.)
- **Escalate when:** The video still fails after a sign-in and a browser change, or a quiz reset is requested. See "Hand off to a person".

### 7. Login, email and account access (about 6 primary matches, about 44 in total)

- **Symptoms:** The user cannot log in. The user says Google login does not work. The user is asked to confirm they are not a bot. The user is sent to the wrong page after login.
- **Likely cause:**
  - The digest does not give a cause for the Google-login case. [#62094] (Duplicate ticket, no reply. Unknown.)
  - The bot check is from the video site, not from the login. [#62112] (Suggested.)
  - On a separate Frappe site with the Education app, the default portal settings send users to the education portal. [#78477] (Suggested. This is a Frappe site setting, not a Frappe School fault.)
- **Fix or steps:**
  - Ask which email the account uses. Check that email first. Do not ask for a password.
  - Bot check: ask for a different browser or a private window. [#62112]
  - Wrong landing page on a self-hosted site: see the Education app notes. [#78477]
- **Escalate when:** The account needs a change of email, a merge, or a deletion. See "Hand off to a person".

### 8. Course, pricing and eligibility questions (about 11 primary matches)

- **Symptoms:** The user asks which course to take, the difference between two prices, whether a course is live or self-paced, or whether a course is for their role.
- **Likely cause:** The information is on the course page. Some questions need the sales team.
- **Fix or steps:**
  - Self-paced certification: no live training. Prepare with the course content and the resources in the batch. [#63242] (Suggested.)
  - Free courses: the assignment is for practice only. The certificate is paid. [#64710] (Suggested.)
  - No prerequisites are needed for the ERPNext certification. Free courses are suggested to prepare. [#59170] (Suggested.)
  - Digital certificate is the final certificate. No physical certificate is sent. [#65091] (Suggested.)
  - Group payments are per user. A group payment link can be set up on request. [#59673] (Suggested.)
- **Escalate when:** The user asks about a custom batch, a company program, a training partner, or a discount. See "Hand off to a person".

### 9. Noise to ignore: bounces, out-of-office, spam and test emails (about 28 primary matches, plus about 41 unsorted)

- **Symptoms:** Delivery failure notices. Out-of-office replies. Marketing and vendor pitches. Test messages. Automated "awaiting your response" follow-ups.
- **Likely cause:** The support mailbox receives mail from outside. Many tickets are not from users.
- **Fix or steps:**
  - Delivery failure notices and out-of-office replies: close without a reply. [#56614 and many similar tickets] (Suggested.)
  - Vendor and marketing pitches: close. Do not reply.
  - Spam complaints from a user: pass to a person. [#65486] (Suggested.)
- **Escalate when:** A real user is in the thread, or a complaint about spam, a data request, or a security issue appears.

## Known bugs and limits

- **Large video upload fails.** Open. Staff said it was an issue on their side and a fix was in progress. [#84228]
- **Auto-enrollment after payment sometimes fails.** Open. Staff create the record by hand each time. [#63316, #62782]
- **Some payment gateways fail for some countries.** Known limit, open. [#82642]
- **Check In Progress stuck for days.** Partly fixed. The November checker outage is fixed. Other stuck cases still come in. [#82761, #81501]
- **Plagiarism score flags a real match.** By design. Staff review the match. A high score means the user must redo the day. [#66985]
- **Certificate version or name wrong.** Fixed case by case by staff. Not automatic. [#66622, #67618]
- **Enroll button not working in one language batch.** Open. Staff said they were looking into it. No fix reply. [#62204]
- **Only one certificate on the partner profile.** By design. [#56964]
- **Downloadable video files are not offered.** By design. [#83436]
- **Quiz retake needs a staff reset.** By design. One-time exception only. [#82343]
- **Assignments for free courses are for practice only.** By design. [#64710]
- **Evaluation attempts that were cancelled do not count.** By design. [#81613]

## Hand off to a person

The assistant must not handle these alone. Tell the user the request goes to the team, and collect the facts first.

- Billing and refunds: refunds, re-charges, invoice or GST changes after payment, billing name changes, and payment disputes. Examples: [#61828, #65646].
- Account access: login email changes, merging accounts, password or account recovery that needs a staff check, and a request to transfer a certificate to another account.
- Data recovery and deletion: a data deletion request, a data subject request, or a request to restore deleted attempts or records. Examples: [#63989, #81993].
- Evaluation rule exceptions: deadline extensions, change of an evaluation status (for example passed to failed), a new attempt outside policy, and an override of a plagiarism flag. Examples: [#59514, #65685].
- Plagiarism appeals and grader disputes. Examples: [#66985, #76137].
- Security reports and spam complaints.
- Feature requests: downloadable videos, new course formats, new certificate types. Example: [#83436].
- Partner, sales and company requests: training partner applications, company or team programs, sponsorships, and corporate training quotes. These go to the sales team. Examples: [#61337, #64925].

## Ask the user first

Collect these facts before you give a fix. Never ask for a password, a card number, or a full bank detail.

- The course and batch name, for example the ERPNext certification batch or a Frappe Framework batch.
- The email address on the account. Check that it is the account, not a guess.
- The day number of the assignment and the exact status shown on the portal (for example "Check In Progress", "Passed", or "Failed").
- The exact error text, and a screenshot of the portal page and of any email received.
- The payment ID and the date of payment, if it is a payment problem.
- The country of payment, if the payment page stops.
- Whether the user is on the portal in a normal browser or in a private window, and which browser.
- Whether the user was enrolled before, and in which batch (an old batch may still give access).
- For a video problem: whether the user is signed in to the video site, and which device they use.
