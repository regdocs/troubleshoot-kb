---
title: "Frappe Lending"
slug: "frappe-lending"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-05"
period_end: "2026-12-08"
ticket_count: 237
summary: "Frappe Lending is an app for ERPNext. It runs loans end to end. It handles loan products, disbursements, repayment schedules, demands, collections, penalties, restructures, write-offs and the postings that go to the ledger. Many customers use it through their own loan system, which calls the Lending"
---

# Frappe Lending

Frappe Lending is an app for ERPNext. It runs loans end to end. It handles loan products, disbursements, repayment schedules, demands, collections, penalties, restructures, write-offs and the postings that go to the ledger. Many customers use it through their own loan system, which calls the Lending APIs.

## Scope

- Period covered: 2026-01-01 to 2026-12-11.
- Ticket count for this product: 237 (from the digest).
- Breakdown by ticket type (from the digest): To Validate 107, Bug 97, Feature Request 6, Deploy issues 4, Customization 4, Error Report 3, no type 3, Performance 2, Invalid 2, Functional Query 2, Site Down 1, Service Request 1, Server Down 1, Non Replicable 1, FC Storage 1, FC Invoice/Billing 1, Data Issue 1.
- Status (from the digest): Closed 227, Replied 10.
- The counts are approximate. A ticket can match more than one cluster, so the cluster counts add up to more than 237.
- Most tickets come from a small number of heavy users. Their loans were often migrated from an older version. Read the clusters with that in mind.

## Common problems

### Negative or wrong principal, due and POS values

About 30 tickets. Typical titles: "Future principal reflecting negative values", "Principal not due showing negative", "Pending principal showing wrong value", "interestAccruedNotDemanded is negative".

Symptoms: The due details API or the loan view shows a negative future principal, principal not due, or pending principal. The POS (principal outstanding) may be wrong or zero while the status says Disbursed. Reposting the account does not clear it.

Likely cause: The loan master holds the wrong total payable or total interest payable. This is common on loans moved in from an older system. Demands that were allocated during an earlier repost can also leave bad values behind. A repost cannot fix bad source data.

Fix or steps:
1. Check the loan master totals (total payable, total interest payable, tenure) against the loan letter. Do not change them yourself. Ask staff to correct them.
2. After the totals are corrected, repost the account from the first affected date. Staff can do this with the Reposting Tool.
3. Check the due details again. Several tickets were closed after this order was followed. Examples: 66788, 73884, 76095, 82635.

Escalate when: the values are still wrong after the totals are corrected and a repost is done. Escalate for every change to a loan's data. Only staff can change loan records. Refs: 57035, 57593, 58005, 61174, 66788, 73884, 76095, 82635, 83622.

### Reposting Tool failures

About 40 tickets. Titles: "Reposting issue", "Reposting tool timeout", "Not able to repost", "TypeError: cannot unpack non-iterable NoneType", "RQ job failed".

Symptoms: The repost job fails, times out, or stops with a Python error. Some accounts repost only after a second try. Some jobs run in parallel and clash.

Likely cause: Reposts of old repayments can run into bad or missing demand rows. Parallel repost runs can clash. Some errors were code bugs that were later fixed in a release.

Fix or steps:
1. Check the error log and the job log for the loan.
2. Look for missing or wrong demand rows and the loan master totals first (see the cluster above). A repost on bad data fails again.
3. If the repost failed because of a clash, run it again alone. Ticket 72176 says a failed repost of an old repayment can be submitted from the UI.
4. Make sure the lending app is on the latest version for the site. Some errors were fixed in ERPNext v15 and v16 releases (69416, 70468).

Escalate when: the repost still fails after steps 1 to 3, or it fails with a Python error that is not in the release notes. Refs: 57242, 58670, 61026, 61883, 70468, 72176, 78751, 82192.

### Write-off and settled status is wrong

About 20 tickets. Titles: "Written off account status issue", "Settled accounts not reflecting in write-off report", "Write-off entries posted twice", "Missing write-off entry for full settlement".

Symptoms: An account that is written off still shows Disbursed. A settled account shows Written Off. Settled accounts are missing from the write-off report. A second write-off entry appears after a cancel.

Likely cause: The status update did not run. One case was a naming-series lock during processing (61566). Other cases came from a cancel and repost done in the wrong order (59037, 68238).

Fix or steps:
1. Check the status and the write-off entries for the account. Do not cancel write-off entries by hand.
2. Ask staff to correct the status. Staff have deployed fixes for this in the past (64084, 83622).
3. Repost the account after the status is corrected.

Escalate when: the status is still wrong after a repost, or the write-off report still misses the account. Refs: 56740, 58534, 59037, 61566, 64084, 67677, 75375, 77241, 80131.

### Report and ledger downloads fail

About 25 tickets. Titles: "Unable to download custom ledger report", "Unable to generate report", "TB report download issue", "Overall demand report issue".

Symptoms: A custom ledger, general ledger, TB or demand report stops on download or shows a timeout. A TB report can show zero values.

Likely cause: The report runs longer than the report timeout. After an upgrade, the timeout was set to 0 in one case (75690).

Fix or steps:
1. Ask staff to raise the report timeout. Ticket 71879 raised it from 1500 seconds to 3600 seconds. The report then ran. (The reporter confirmed it ran.)
2. For a report that still fails, ask staff to check the timeout setting first.
3. Treat the zero TB report values as open (see Known bugs).

Escalate when: the report still fails after the timeout is raised, or the values are wrong. Refs: 59125, 71879, 73477, 75468, 75690, 80800, 84033, 84034, 84035.

### Repayment schedule or demand is wrong

About 25 tickets. Titles: "Mismatch of EMIs paid in repayment schedule", "Wrong demand generated", "Last EMI issue", "Demand on wrong date", "Maturity date issue".

Symptoms: The number of EMIs is wrong. Two EMIs are merged into one. A demand is on the wrong date. The maturity date is wrong. A demand is created that should not exist.

Likely cause: The migrated schedule does not match the new one. The loan master totals are wrong. Some demands were created on a date that does not match the loan's repayment start date. In one case the BPI date was counted as part of the tenure during a reschedule (61050).

Fix or steps:
1. Compare the migrated schedule with the new schedule row by row.
2. Check the loan master totals, the tenure and the repayment start date.
3. Ask staff to correct the data, then repost from the first wrong date.

Escalate when: the schedule is still wrong after the repost, or the cause is unclear. One ticket (80242) has no root cause yet. Refs: 56842, 60122, 60444, 61050, 65105, 73037, 75246, 76727, 80242.

### Collections allocated to the wrong place

About 20 tickets. Titles: "Allocation issue", "Overdue still showing after payment", "Amount going to excess", "Interest allocation".

Symptoms: The customer pays, but overdue still shows. Money goes to excess or to an advance when it should clear dues. Interest or charges take the payment before principal.

Likely cause: Two causes come up most. (a) The Collection Offset Sequence in the company or loan product sets the order. This is by design, so check it first (79875, 80512). (b) The loan master totals are wrong, so the allocation runs on bad numbers (76095).

Fix or steps:
1. Check the Collection Offset Sequence for the collection type (for example Standard Asset or Settlement). Check the company master and the loan product.
2. If the order is correct, check the loan master totals.
3. Ask staff to repost from the date of the first wrong collection.

Escalate when: the sequence is correct, the totals are correct, and the allocation is still wrong. Refs: 60155, 61191, 62532, 70292, 76095, 76380, 78260, 79875, 81237, 81887.

### Documents stuck in draft or failing to submit

About 12 tickets. Titles: "Collections stuck in draft", "Cases stuck in draft", "Unable to submit repayment: account is required", "Unable to submit loan doctype".

Symptoms: A collection or repayment stays in Draft. Submit fails with "Account is required" or a similar message. A disbursement shows Not Saved after submit.

Likely cause: An error in the error log stops the submit. After a move to version 16, some company master fields that were select fields in version 15 are empty. Without them the offset or account step fails (63137).

Fix or steps:
1. Open the error log for the document. Read the first error line.
2. Check the company master fields for the collection offset sequence and the accounts. Fill them if they are empty.
3. Submit again. If it still fails, send the error log to staff.

Escalate when: the error log shows a code error, or the document is still in draft after the fields are set. Refs: 61733, 62155, 63065, 63137, 67088, 74837.

### API timeouts and 5xx errors

About 20 tickets. Titles: "504 gateway timeout", "API timeout for write-off", "Collection posting API failing", "Bulk due details API".

Symptoms: A call to the repayment, due details, write-off, waiver, cancel or bulk API returns 504, 500 or a timeout. Some calls succeed on a second try.

Likely cause: The call runs a long job inside the request. Large batches take too long. Some timeouts came from a code path that was later fixed in ERPNext.

Fix or steps:
1. Send fewer records in one call. Ask the lending team for the batch size limit (71865).
2. Check the error log and the RQ job log for the call.
3. For write-off and collection timeouts, check whether the fix is in the current ERPNext version (67740, 63270).

Escalate when: the timeout repeats with a small batch, or it stops a close or month-end run. Refs: 58716, 60487, 61201, 61912, 63270, 64843, 65412, 67740, 71865, 74500, 84032.

### Restructure gives wrong results

About 18 tickets. Titles: "Watch period not reset", "Restructure charges not updated", "Interest for the first EMI is wrong", "GL posting during restructure", "Credit note not generated for restructure".

Symptoms: After a restructure, the watch period or the NPA status is wrong. Restructure charges do not capitalise. The first EMI carries the full month's interest. GL entries do not match.

Likely cause: Restructure logic was changed in several releases. Some gaps are still open. Restructure charges need a custom field on the restructure master before they feed into the next demand (62795).

Fix or steps:
1. Check the restructure master, the charges and the watch period settings.
2. Check the loan status after the restructure and the GL entries for it.
3. Send the case to staff with the restructure name. Do not restructure again.

Escalate when: any restructure result is wrong. Restructure fixes need a code change and a UAT check first. Refs: 57631, 57634, 58517, 58638, 58943, 59536, 59538, 59539, 61007, 62795, 78580, 83228.

### Ledger and GL postings are wrong

About 15 tickets. Titles: "Repayment not in General Ledger", "Opening balance mismatch", "Wrong ledger entry", "Posting date differs from creation date".

Symptoms: A repayment is missing from the GL. The opening balance of a month does not match the closing balance of the month before. A posting has the wrong voucher or the wrong amount.

Likely cause: A code bug in a repost (voucher subtype) was fixed in a release (74636). Opening balance differences came from old GL data that was never patched (64544). Posting date differences come from back-dated reposts.

Fix or steps:
1. Compare the loan's repayment entries with the GL entries for the same date.
2. Check the lending app version. Update it if it is behind.
3. Ask staff to check whether old GL data needs a patch. Do not edit GL entries by hand.

Escalate when: a GL entry is missing after the app is updated, or any amount in the GL is wrong. Refs: 59712, 59714, 62960, 64544, 65792, 73209, 74636, 77347.

### Closure and status issues

About 12 tickets. Titles: "Account closure issue", "Loan closed but excess present", "Closed with due still shown", "Unable to close loan".

Symptoms: The loan is fully paid but cannot be closed. The status shows Closed while dues or excess are still there. Closure amount from a letter does not post.

Likely cause: Pending POS, stale totals or an excess amount that was not allocated. Closure checks run on these values.

Fix or steps:
1. Check the POS, the excess and the dues in the due details API.
2. If the values are right but the status is wrong, ask staff to update the status.
3. If the values are wrong, use the repost steps above.

Escalate when: the loan cannot be closed after the values are right, or the closure letter amount does not post. Refs: 57321, 61380, 62513, 62532, 63083, 72482, 80003, 80801.

### Interest, penalty and charge values are wrong

About 15 tickets. Titles: "Penal interest calculation", "Charge demands showing double", "totalFeeOverdue doubled", "Penalty collection not created", "Double pre-closure charges".

Symptoms: Penalty or interest is calculated wrongly after a bounce or late payment. A charge shows twice. A penalty collection is not created.

Likely cause: Bounce and penalty logic, or a charge created twice during a pre-closure or cancel. Some fixes were deployed. Some cases are expected results after a repost (78223).

Fix or steps:
1. Check the charge rows on the loan and the bounce or penalty entries.
2. Check whether the value is correct after a repost before you report it.
3. Ask staff to patch the charge rows if they are duplicates.

Escalate when: a charge is duplicated, or penalty is wrong after the repost. Refs: 58097, 61565, 67674, 68238, 78223, 82251, 82826.

### Upgrades and migrations change loan behaviour

About 20 tickets, mostly after the move to version 16 (Oct to Dec peak). Titles: "Demands generated for past instalments", "repayment_start_date not saved", "New link from repayment schedule created for all loans", "Repayment frequency wrong", "Workflow states reset on update".

Symptoms: After an update, old loans get extra demands or links. A salary slip deducts several past instalments at once. Some fields do not save on loans made after the migration. Workflow states reset.

Likely cause: Version 16 changed how demands and schedules are built for loans created in version 15. The lending app version on the site may not match the ERPNext version. Some fixes were in develop or version 16 but not in the version the site ran.

Fix or steps:
1. Check the lending app version and the ERPNext and HRMS versions on the site. They must match the release notes.
2. Update the lending app to the latest patch of the version you run.
3. For old loans that got extra demands, ask staff to check which demand rows were created by the update.
4. Ask the lending team before you run any migrate on a live site.

Escalate when: any loan gets extra demands after an update, or any migrate changes workflow or fixture data. Refs: 74837, 80512, 80970, 81189, 81212, 83685, 84485, 84579.

### Loan deductions missing from salary slip

About 8 tickets. Titles: "Loan repayment not deducted from salary", "Unable to process loan repayment via salary", "Loan amount not deducted".

Symptoms: The salary slip shows no loan deduction, or deducts the wrong amount. A repayment entry is not created from the slip.

Likely cause: The loan demand for that month does not exist. Some setups do not have an offset sequence for Standard Asset. In some cases, the salary slip did not follow the EMI demand (70342). A fix was released in lending and HRMS.

Fix or steps:
1. Check the loan demand for the month of the slip.
2. Check the Collection Offset Sequence for Standard Asset in the company or loan product (80512).
3. Update the lending and HRMS apps to the released version. Then repost from the earliest missing demand month (78895).

Escalate when: the demand exists, the sequence is set, and the slip is still wrong. Refs: 70277, 70342, 73243, 74857, 78895, 80512.

## Known bugs and limits

- Negative or wrong principal after migration. By design: the system cannot fix bad source data. Fix the loan totals, then repost. Status: Verified in several closed tickets (for example 66788, 73884).
- Repost failures on old repayments under parallel runs. Open or workaround: submit from the UI (72176). Status: not fixed in the code.
- Report timeout. Fixed for the case in 71879 by raising the timeout to 3600 seconds. Permanent fix is open for one client (75690). Status: partly fixed.
- Collection allocation follows the Collection Offset Sequence. By design (79875).
- Penalty recalculated after a repost. Expected behaviour in one case (78223).
- Restructure watch period and charge capitalisation. Partly fixed. Fixes were deployed to UAT first (59536). Status: check the release before you promise a fix.
- Lending app workflow states are reset on every migrate for some versions (84485). Status: Replied, open.
- Loan Disbursement GL entries missing the party (84579). Status: Replied, open.
- TB report shows zero values (84033, 84034, 84035). Status: Unknown. Under review.
- Opening balance mismatch after old GL data. Code fixed. Old data not patched (64544). Status: by design until data is patched.
- Repayment mode differs between API and UI (81955). Status: Closed, fix not stated in the digest. Unknown.
- Repayment start date not saved on loans made after migration. Fixed in version 16 develop. Version 15 needs a client script (80970). Status: fixed in a later version.

## Hand off to a person

The assistant must not handle these alone. Send them to a person on the support team.

- Billing, refunds and invoices. Examples: a refund for an excess amount (74963), a Frappe Cloud invoice (FC Invoice/Billing type).
- Account access. Examples: access to the Frappe ticket tool or to a Frappe Cloud bench for a user (60291, 71077).
- Data recovery. Examples: restoring a backup into a UAT site (73074), a disaster recovery drill (65139), missing loans or records that need a database fix.
- Any change to a loan record, a loan status, a loan master total, or a GL entry. Only staff can make these changes.
- Security reports. Examples: a cookie flag or an upload risk (58294, 58773). Do not discuss the details. Send them to the security intake.
- Feature requests and support plans. Examples: a bulk repayment API change (58279), a support plan request (80923), a request to capitalise restructure charges (58517).
- Infrastructure. Examples: server down, storage full, site down, deployment failure (69013, 72822, 74617, 75500, 82795).

## Ask the user first

Collect these facts before the assistant gives any steps:

- The lending app version and the ERPNext, HRMS and Frappe versions on the site.
- The product version: version 15 or version 16. Ask if the loan was created before or after the upgrade.
- The loan ID (the loan name, for example one that starts with ACC-LOAN). Do not repeat the site name in any public reply.
- The exact error text, the time it happened, and the error log name if one exists.
- What changed just before the problem: an upgrade, a migrate, a repost, a cancel, a restructure, or a new loan product.
- Whether the problem is on a single loan or many loans. Ask for the count and one example.
- For API problems: the endpoint, the batch size, the response code and the time of the call.
- For report problems: the report name, the date range and whether the timeout was raised before.
- Whether the same problem came up before on this loan, and the ticket number if it did.
