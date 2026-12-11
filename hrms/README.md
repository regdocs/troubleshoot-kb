---
title: "HRMS"
slug: "hrms"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-01"
period_end: "2026-12-06"
ticket_count: 718
summary: "HRMS is Frappe HR, the open-source HR app built on the Frappe Framework and ERPNext. It covers employees, attendance, shifts, leave, expense claims, employee advances, loans, appraisals, recruitment, and the HR mobile app. India Payroll is a separate app that adds Indian payroll rules such as PF, ES"
---

# HRMS

HRMS is Frappe HR, the open-source HR app built on the Frappe Framework and ERPNext. It covers employees, attendance, shifts, leave, expense claims, employee advances, loans, appraisals, recruitment, and the HR mobile app. India Payroll is a separate app that adds Indian payroll rules such as PF, ESI, professional tax and TDS. Payroll answers here depend on settings in both apps.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Tickets in the digest: 718.
- By ticket type: To Validate 272, Bug 238, Functional Query 51, Feature Request 32, Customization 22, How to 17, Data Issue 14, no type 14, Deploy issues 11, Non Replicable 9, UI/UX 6, Invalid 6, Duplicate 4, Service Request 3, Sales Query 3, Performance 3, User Issue 2, Unsupported Plan 2, Internal 2, Error Report 2, Version Upgrade 1, Site Related 1, Site Down 1, Sentry Alert 1, Partner Customizations 1.
- By status: Closed 646, Resolved 44, Replied 23, Awaiting Approval 4, Open 1.
- Per month: Jan 72, Feb 87, Mar 49, Apr 106, May 66, Jun 64, Jul 59, Aug 66, Sep 64, Oct 54, Nov 22, Dec (1 to 11) 9. April was the peak, mostly from the move to version 16.
- Peaks by cluster: attendance in Aug and Jan, migrations in Apr and Feb, payroll in Sep and Feb, leave in Apr, expense claims in May, permissions in Feb.
- About 345 tickets end on an automatic "awaiting your response" message. For these, the digest shows no fix.
- These counts come from the digest and are approximate. Cluster counts use keyword matching, so treat them as rough.

Fix labels used below: **Verified** means a support reply says the fix was tested. **Fixed in release** means support named the release that has the fix. **Suggested** means the steps come from a reply, but no customer confirmed them. **Unknown** means the digest has no answer.

## Common problems

### 1. Attendance is missing, marked absent, or wrong (about 111 tickets)

**Symptoms:** Attendance is not created after check-ins. An employee is marked absent on a holiday or weekly off. The check-in list shows only "Out". The other half of a half-day shows as absent. "Mark Attendance" on a shift type does nothing. The Monthly Attendance Sheet shows duplicate or odd statuses. [#57584, #57567, #58268, #81463, #77393, #73090, #77781, #60619]

**Likely cause:**
- Auto attendance runs from the shift type. The shift needs Enable Auto Attendance. Last Sync of Checkin must be later than the shift end time, plus any buffer. [#57584, #77781]
- Absent is set on purpose when a shift has no check-in for a day. This leaves room for manual attendance or a leave application. [#57567]
- The holiday list on the shift type wins over the employee's own holiday list. [#77393, #81463]
- Payroll that runs before attendance is marked treats the missing days as absent. [#79743]
- A relieving date stops auto attendance after that date. [#75993]
- Overlapping shifts at checkout time can map the wrong shift (#58214, #60680). A custom server script on Attendance can block marking (#59515, #60532).

**Fix or steps:**
1. Open the shift type. Check Enable Auto Attendance, Process Attendance After, and Last Sync of Checkin. (Suggested, #77781, #60619)
2. Check the holiday list on the shift type, and the holiday list assigned to the employee. (Suggested, #81463)
3. For a day with no check-in, mark attendance by hand or ask for a leave application. (#57567)
4. For a half-day, the employee submits a half-day Leave Application. On approval, the other half is marked. (#64285)
5. Two half-day leave applications on the same date are allowed. This is by design. (#80042)
6. If a custom script touches Attendance, disable it and test again. (#60532, Suggested)

**Escalate when:** Check-ins exist but attendance is still not created after the steps. A biometric sync method errors after the version 16 move. [#60814, #60879, Unknown] A traceback appears when marking attendance. [#63728]

### 2. Migration, update and deploy failures (about 97 tickets)

**Symptoms:** Site update or migrate fails. The error names a missing HRMS patch, or says "No module named hrms.patches...". Bench update reports an incompatible app version. The site breaks after the version 16 move. HRMS does not install on a new site. [#59488, #60723, #64761, #64803, #59382, #59383, #64902]

**Likely cause:**
- The bench has first-party apps on the wrong branch. A beta branch was used for HRMS in one case. [#57740, #61614]
- The site runs a patch that is not in the installed HRMS release. Support released fixes in HRMS 15.57.1, 15.58.2, 15.58.8, 16.4.8 and 16.11.0. [#59488, #60723, #62117, #70746]
- A custom app or the Builder app can break the upgrade. [#64917]

**Fix or steps:**
1. Check the app branches on the bench. First-party apps should match the ERPNext and Framework branch, either version-15 or version-16. (Suggested, #57740, #61614)
2. Update the HRMS app to the release named in the support reply. Then update the site again. (Suggested, #59488, #60723)
3. Support often said "re-update the site" for patch errors. [#64761, #64803, #64821] Some customers said the retry still failed. [#64776, #64812, #66611] So treat this as Suggested, not Verified.
4. For a version 16 upgrade, list the apps on the site. Look for custom apps that may hold doctypes the upgrade needs. (Suggested, #64917)
5. To upgrade a site, open the site in the Frappe Cloud dashboard and use the upgrade action in the Actions tab. (#60626)
6. To add HRMS to a site, install it from the site's Apps section in the Frappe Cloud dashboard. (#75156)

**Escalate when:** Migrate fails with a traceback after the app is on the right branch and the latest release. A v15 site does not move to v16. [#59382, #59383, Unknown] The india_payroll module is missing during update. [#74143, Unknown] The site is down. Support asks for a site access approval. Do not approve it for the customer. A person handles it.

### 3. Payroll Entry and salary slip errors (about 96 tickets)

**Symptoms:** Payroll Entry fails or stays in the queue. Salary slips cannot be submitted. Payment days or LWP are wrong. A loan is not deducted. Additional Salary is not applied. The accrual journal entry shows a GST or TDS account error. [#58904, #58906, #59384, #61131, #64165, #79743]

**Likely cause:**
- Attendance was not ready. Salary slips made without a Payroll Entry skip the attendance check, so the full month is used. [#76506]
- The "Send Email for Salary Slip" template uses variables that break submit. [#58906]
- The TDS component is mapped to a GST account. [#59384]
- Loan Accrual Frequency is not set on the company, so loan repayment is not created. [#61131]
- The payroll setting "Include holidays in Total no. of Working Days" changes payment days. [#64165]
- Day-wise pro-rata for a mid-month salary change is not supported. [#62517]

**Fix or steps:**
1. Mark attendance for every day, then create the Payroll Entry. Do not create salary slips by hand. (#76506)
2. Check the account type of the TDS component. It must not be a GST account. (#59384, Suggested)
3. Set Loan Accrual Frequency on the company. (#61131, Suggested)
4. Check the payroll setting for holidays in working days. (#64165)
5. For a mid-month salary change, use Additional Salary for the difference. (#62517)
6. Check the salary slip email template. Use plain field names, not doc.* variables. (#57245 gives the same pattern for leave emails, Suggested)
7. Old salary slips: cancel them and recreate after the data is fixed. (#76586, Suggested)

**Escalate when:** Payroll Entry submit fails with a traceback, or stays in "Waiting in Queue". A Journal Entry for the payroll is wrong. [#81864, #84073, Unknown] A fix needs a cancel or repost of submitted records. Send to a person.

### 4. Leave applications, holidays and half-days (about 78 tickets)

**Symptoms:** Leave cannot be saved or submitted. The error reads "No Holiday List was found for Employee...". The leave type is missing in the leave form or the mobile app dropdown is empty. A leave approver cannot see or approve the application. Two half-day leaves cannot be added for one day. [#61064, #59177, #57831, #62367, #67624, #66611]

**Likely cause:**
- The employee has no holiday list. There is no direct assignment and no company default. [#61064]
- The Employee Self Service role has no Read permission on Leave Type. [#59177]
- The approver comes from the employee's Reports To field and the leave approver setting. [#62367]

**Fix or steps:**
1. Assign a holiday list to the employee, or set the company default. (#61064, Suggested)
2. Give the Employee Self Service role Read on Leave Type and the other leave doctypes it needs. (#59177, Suggested)
3. Set Reports To on the employee. Check that the approver has the role to open the application. (#62367)
4. For a half-day, the employee submits a half-day Leave Application. On approval, the attendance for the other half is created. (#64285)
5. Two half-day leave applications on one date are allowed. (#80042)

**Escalate when:** Leave cannot be submitted after the holiday list is set. Approval fails with an error after the fix is released (site not updated yet, #66611). Approval shows "server is busy" (#73449).

### 5. Expense claims and employee advances (about 72 tickets)

**Symptoms:** An expense claim cannot be submitted: "Return amount cannot be greater than unclaimed amount". Payment from an Employee Advance does not mark it Paid. A Payment Entry cannot be created. The unclaimed amount is wrong. An exchange gain or loss entry appears when both accounts are in the same currency. Rejecting a claim fails with "Could not find Against Voucher No". [#63142, #65024, #56682, #78173, #64172, #76434, #66782]

**Likely cause:**
- The advance was never paid (Paid amount is 0). A return entry against it is invalid. [#65024]
- The advance account is not of type Receivable. [#56682]
- The company has no default bank or cash account, and the advance has no Mode of Payment. [#78173]
- Expense Claim Approval Status is on permission level 1. Only a role with write on level 1 can submit. This is by design. [#57897]
- The advances table fetches all open advances for the employee. This is by design. [#68793]
- An Employee Advance and an Expense Claim are two separate documents. This is by design. [#72480]

**Fix or steps:**
1. Check the advance: is it paid, is the account a Receivable, is a Mode of Payment set, and is a default bank or cash account set. (Suggested, #56682, #78173)
2. Check that the approver role has write on Approval Status (permission level 1). (#57897, Suggested)
3. Link only the advance you need in the advances table of the claim. (#68793)
4. Approver emails are set in the Notification doctype. (#60985)
5. Approving through the workflow action button works in a test. (#60958, **Verified** by support test)
6. A claim that was paid after rejection was a bug. A fix PR was raised. (#59827, Fixed in release, release unknown)

**Escalate when:** Reject or repost needs a data patch on the ledger. [#66782, #77818] Exchange gain or loss appears when it should not. Support may run a patch on the site. [#76434] The unpaid claim report shows a wrong account. [#80315]

### 6. Leave allocation, balance and carry forward (about 51 tickets)

**Symptoms:** Earned leave is not added for some months. Leave balance is short or negative. Carry forward shows when it is turned off. Carry forward is capped. One leave application cannot cross two allocation records. The leave policy cannot be changed after assignment. [#74137, #77456, #71142, #80833, #69767, #73503]

**Likely cause:**
- Maximum Leave Allocation Allowed per Leave Period is a cap on the balance. It does not set carry forward. [#71142, #83517]
- A Leave Policy Assignment is fixed after it is created. The fix is to cancel and recreate it. [#77456]
- Earned leave follows the Earned Leave Frequency and the allocation date. [#57484]
- Leave allocation records cover fixed periods. An application that spans two records is refused. [#80833, Unknown]

**Fix or steps:**
1. Check the Leave Type cap and the Leave Period dates. (#71142, Suggested)
2. To correct carry forward or allocation, cancel the Leave Allocation and create it again from the Leave Policy. (#77456, Suggested)
3. For earned leave, check Is Earned Leave, Earned Leave Frequency and the allocation day. (#57484, Suggested)
4. For pro-rata earned leave after probation, set the effective from and to dates. Do not assign the policy. (#57928, Suggested)

**Escalate when:** The scheduler did not credit earned leave for some months. [#74137, #80328, Unknown] The leave balance report still shows wrong totals after the fix is released. A leave balance is wrong because of a custom app. [#60168]

### 7. India Payroll tax and statutory deductions (about 48 tickets)

**Symptoms:** TDS differs from the customer's own calculation. Old regime tax is not calculated. Professional tax is wrong, or the report shows a server error. PF or ESI is wrong after a wage ceiling change. The ECR file shows wrong NCP days. Payroll will not run without an income tax slab. [#56778, #76586, #62929, #79994, #83675, #66389]

**Likely cause:**
- The salary structure assignment has no income tax slab, or tax is not set to automatic. The Opening Balances tab shows only when both are true. [#65218, #66389]
- Marginal relief must be set in the Marginal Relief Threshold Limit field on the Income Tax Slab. [#56862]
- No default tax slab or tax exemption exists. The company must set them up. [#58078]
- The PF wage ceiling change needs an updated PF formula on version 15. India Payroll is already compatible with version 16. [#79994]
- The company decides from which month new PF rules start. [#79108]
- Professional tax exemption for employees over 65 was released in an India Payroll patch. [#82961]
- A fortnightly payroll CTC fix was released in HRMS 15.58.8 and 16.4.8. [#62117]

**Fix or steps:**
1. Check the salary structure assignment: an income tax slab is set and tax is automatic. (Suggested, #65218, #66389)
2. Set the marginal relief threshold on the tax slab. (#56862, Suggested)
3. If a declaration changes tax, cancel the affected salary slips and create them again. (#76586, Suggested)
4. For PF on version 15, update the PF formula as in the support reply. Check the wage component name first. (#79994, Suggested)

**Escalate when:** The customer asks what the law requires. Hand to a qualified tax advisor. Figures are disputed. [#56778, #70232, #83295] Bugs still open: ESIC disable (#83226, Unknown), ECR NCP days for a mid-month change (#83675, Replied, no fix in digest), and a total income tax mismatch (#83295, Unknown).

### 8. Permissions, roles and reporting lines (about 46 tickets)

**Symptoms:** A user cannot see a doctype, an employee, or leave applications. A manager cannot see some reportees. The tree view ignores User Permissions. An HR user cannot set an employee to Left without System Manager. The assigned-to user is set on new documents by default. [#59177, #59517, #64446, #69782, #78884, #79666, #81587]

**Likely cause:**
- The role is missing Read or Write on the doctype. [#59177, #78333]
- The employee's Reports To field is wrong. Each employee has one superior, and the chain cannot loop. [#60113]
- A bulk import or a change to Reports To can hide records. [#59517]
- The "Permitted Documents For User" report lists every employee record the user can read. This is expected. [#81587]

**Fix or steps:**
1. Check the user's roles against the doctype. Use the role permission manager. (Suggested, #59177)
2. Check Reports To on the employee (#60113) and User Permissions for the user. (Suggested)
3. The tree view User Permissions bug was fixed in version 15.61.0. The version 16 case has no reply in the digest. (#69782, #78884)

**Escalate when:** "Hide Descendants" stops a manager from seeing an attendance request. [#75617, Unknown] HR users cannot change status without System Manager. This fix was planned for a later release. [#64446, Fixed in release]

### 9. Recruitment and job applicants (about 20 tickets)

**Symptoms:** A resume cannot be uploaded in the job application web form. A job applicant cannot be created for an open job opening. A job opening cannot be closed after an employee is created. The workflow does not show on the applicant. Two applicants are merged into one. [#64672, #73275, #62538, #72401, #60475, #74520]

**Likely cause:**
- The Job Application web form is a standard form. Its fields cannot be changed. A new web form must be created. [#62637]
- The workflow update field values must match the recruitment stage options. [#60892]
- The job opening close bug was fixed in a v15 hotfix. [#72401]

**Fix or steps:**
1. Make a new web form on the same doctype for custom fields. (#62637, Suggested)
2. Make the update field values match the recruitment stage options. (#60892, Suggested)
3. Update the site to the hotfix release for closing job openings. (#72401, Fixed in release)

**Escalate when:** Resume upload fails for a live job form. Support asked for site access (#64672). Customisation of the recruitment flow is outside support. Refer to a partner. [#59710, #60590]

### 10. Mobile app check-in, login and install (about 15 tickets)

**Symptoms:** The check-in button shows "Check Out" after a missed checkout. The app shows success, but no check-in exists for that date. A custom field does not show in the app. The weekly off does not show in the mobile calendar. Geolocation is denied on Android. A login error appears on a site. The app does not install. [#76124, #79589, #77091, #59535, #56866, #68520, #72437, #64902]

**Likely cause:**
- The button label is based on the last Employee Checkin log type. [#76124]
- The app shows success when the server replies. A slow network can hide a failed save. [#77091]
- Custom fields on Employee Checkin do not show in the mobile app. Custom fields on Expense Claim, Leave Application and Attendance Request do show. [#59535]
- A site-level Gravatar setting can block login. [#72437]

**Fix or steps:**
1. To turn off check-in and check-out in the mobile app for all users, change HR Settings. There is no per-employee switch. (#56703, Suggested)
2. If a checkout was missed, add the missing checkout log for the employee and check the button again. (#76124, Suggested)
3. For login errors on a site, remove the Gravatar URLs in the site settings. (#72437, Suggested)
4. Install HRMS from the site's Apps section in the Frappe Cloud dashboard (#75156). Use the HRMS mobile app for location check-ins (#68520).

**Escalate when:** A check-in is not saved for a date. The check-in button is missing for many staff. [#80750, #84267, Unknown] The site cannot be reached. [#79840, Unknown]

### 11. Reports and dashboards (about 9 tickets)

**Symptoms:** A report does not load (Monthly Attendance Sheet, Shift Attendance, Salary Register). "Not permitted" shows on the Employee Leave Balance report. The professional tax report shows a server error. The Salary Register ignores the system date format. [#56909, #75583, #62929, #79908]

**Likely cause:**
- The role has no permission on the report. [#75583, Unknown]
- The professional tax report was disabled while a fix is planned. [#62929]
- The Monthly Attendance Sheet holiday count was fixed in a release. [#74974, Fixed in release]

**Fix or steps:**
1. Check report permissions for the role. (#75583, Suggested)
2. Update the site to the release with the fix. (#74974)

**Escalate when:** A report shows a traceback. A report total does not match the records, and the records look right.

### 12. Appraisals, performance and employee records (about 11 tickets)

**Symptoms:** KRA is empty on a goal. Goals are not fetched from an appraisal template. The performance progress bar is wrong. The employee naming series reverts after a migration. A bulk import fails with "Document has been modified". [#61061, #80807, #62930, #79485, #63747]

**Likely cause:**
- The KRA on a goal comes from the appraisal, based on the appraisal cycle set on that appraisal. [#61061]
- Naming series set in a customization must be exported to the custom app, or it reverts. [#60255]
- A "Document has been modified" error is a stale form. A fix was released. [#63747, Fixed in release]

**Fix or steps:**
1. For monthly goals, make a yearly group goal, and add monthly goals as sub-goals. (#57772, Suggested)
2. Set the KRA on the appraisal, then create the goal from it. (#61061, Suggested)
3. For the import error, refresh the page and import again after the update. (#63747)

**Escalate when:** The naming series keeps reverting after each migration. [#79485, Unknown]

## Known bugs and limits

**Fixed (per support reply):**
- Leave allocation with valid dates refused to submit. Fixed in HRMS 15.54.3. (#56626)
- Half-yearly earned leave ignored the leave period. Fixed in HRMS 16.11.0. (#70746)
- Payroll CTC and tax for fortnightly periods. Fixed in 15.58.8 and 16.4.8. (#62117)
- Professional tax exemption for employees over 65. Fixed in an India Payroll patch. (#82961)
- Leave approver issue fixed in a pull request. (#65608). The self-approval block was still in review. (#64104)
- Job opening could not be closed after employee creation. Fixed in a v15 hotfix. (#72401)
- Expense claim exchange gain or loss on same-currency advances. Fixed for old records by a patch on the site. (#76434)

**Open or no answer in the digest:**
- Two half-days, one paid and one unpaid, show the wrong leave days on the attendance sheet. Support said it is an edge case not handled yet. (#56955)
- If Process Attendance After is not respected, the other half of a half-day can be marked absent. A separate fix was planned. (#77797)
- Leave Encashment amount cannot be entered per employee. A pull request was raised. (#57202, Unknown release)
- Biometric sync method not allowed after the version 16 move. (#60814, #60879, Unknown)
- Check-in button shows "Check Out" after a missed checkout. (#76124, #79589, Unknown)
- Leave cannot span two allocation records. (#80833, Unknown)
- ESIC disable and ECR NCP days for a mid-month change. (#83226, #83675, Unknown)

**By design or not supported:**
- Absent is set after a shift with no check-in, so manual attendance can be added. (#57567)
- Weekly offs are not shown as holidays in the mobile calendar. (#56866)
- The shift type's holiday list overrides the employee's holiday list. (#77393)
- Maximum Leave Allocation Allowed is a cap, not a carry-forward amount. (#83517)
- Two half-day leave applications on the same date are allowed. (#80042)
- Day-wise pro-rata for a mid-month salary change is not supported. Use Additional Salary. (#62517)
- Employee Checkin custom fields do not show in the mobile app. This needs code. (#60074)

**Feature requests (no date given; send to GitHub):** geofenced attendance (#60064, #72206), a date limit on attendance requests (#76523), absent marked after the shift end with last sync enabled (#75388), a holiday calendar expiry option (#77842), monthly leave expiry for menstrual leave (#73030), and editing the leave policy end date (#56773).

## Hand off to a person

Do not handle these alone. Hand them to a support person.

- **Billing, refunds, trials and plans.** Examples: extend a trial (#66555), and plan-based support limits (#64008, #66987). Do not state plan rules.
- **Account and site access.** Login resets and locked users. Also support requests for site access (12 tickets). Only the site owner can approve access in the Frappe Cloud dashboard.
- **Data recovery and repair.** Restore deleted records, repost ledgers, and fix data with a patch (#77818, #76434, #80175). Do not change records for the customer.
- **Security reports.** Send to the security process. Do not discuss details in the chat.
- **Site down, slow site, or a migration with a traceback.** Examples: #79840, #72248, #73449.
- **Customization and implementation.** Out of support scope. Refer to a certified partner. (#59710, #60074, #80502, #80090)
- **Feature requests.** Refer to a GitHub issue. Do not promise a date. (#75388, #75619, #76523)
- **Custom app code and tax or legal decisions.** Refer to the developer of the custom app (#60168) or a qualified tax advisor (#56778, #83295).

## Ask the user first

Collect these before answering:

- HRMS version and the ERPNext and Framework versions. Add the India Payroll version for payroll questions.
- Whether the site is on version 15 or 16, the branch of each app on the bench, and the exact error text. A screenshot helps.
- What changed recently: an app update, a new holiday list or shift, a new leave period, a biometric change, or an import.
- The doctype and the record ID, and the employee ID and date. Do not ask for names or contact details.
- How the employee checks in: the mobile app, a biometric device, or manual entry.
- For attendance: whether Enable Auto Attendance is on, and which holiday list the shift type uses.
- For payroll: whether "Include holidays in Total no. of Working Days" is on, and whether the income tax slab is set on the salary structure assignment.
- Whether a custom app or a server script runs on the site.
- The user's role, whether they are System Manager, and whether the site has a plan that includes support.
