---
title: "ERPNext"
slug: "erpnext"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-01"
period_end: "2026-12-11"
ticket_count: 10517
summary: "ERPNext is an open-source ERP app built on the Frappe Framework. It covers accounts, stock, sales, purchase, manufacturing, HR, and more. Most users run it on Frappe Cloud. Some run it on their own servers. The app has many modules, and each one has its own rules for posting, cancelling, and reporti"
---

# ERPNext

ERPNext is an open-source ERP app built on the Frappe Framework. It covers accounts, stock, sales, purchase, manufacturing, HR, and more. Most users run it on Frappe Cloud. Some run it on their own servers. The app has many modules, and each one has its own rules for posting, cancelling, and reporting.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Ticket count: 10,517 tickets in the digest. Counts below come from the digest and are approximate.
- Status: Closed about 8,700, Resolved about 1,190, Replied about 475, Awaiting Approval about 120, Open about 30.
- Ticket types (top 20): Bug 2,818. To Validate 2,515. Invalid 1,012. Functional Query 818. No type 566. Feature Request 418. How to 345. Customization 301. Performance 154. Data Issue 142. Non Replicable 140. Site Down 128. Site Related 116. Duplicate 114. Deploy issues 100. Billing 99. Service Request 82. Version Upgrade 81. Unsupported Plan 74. UI/UX 71. Other types make up the last 423 tickets.
- Many tickets close with an automated "awaiting your response" message. That message appears in about 3,400 replies. Treat these as "no reply from the user", not as fixes.
- Volume peaked in May and June (about 1,100 and 1,170 tickets). It fell to about 300 in December, which is a partial month.
- Cluster counts come from subject and description keywords. A ticket can match more than one cluster. The cluster counts add up to more than the total.

## Common problems

Fix status used below:
- **Verified**: an agent reply says the fix worked, or the user confirmed it.
- **Suggested**: the reply gives a step or says a fix was released. Nobody confirmed it in the digest.
- **Unknown**: no clear fix in the digest.

### Sales orders, invoices and pricing (about 1,000 tickets)

- **Symptoms:** A sales order or sales invoice will not submit or save. Price rules conflict. Rates change after an exchange rate refresh. Reserved or projected quantities look wrong. Import of sales invoices fails.
- **Likely cause:** Two or more price rules match the same criteria. Or the item rate comes from the price list, not the value the user typed. Or reserved quantity is out of step with the stock ledger.
- **Fix or steps:**
  - For a price rule conflict, check the Pricing Rule list for rules with the same item, customer, and date range. Disable or edit the extra rule. Suggested.
  - For a rate that resets after an exchange rate refresh, this is the expected behaviour. The system uses the price list selected. Set the rate again on the document. By design [#58806].
  - For reserved quantity that looks wrong, check the Bin and the open sales orders for the item. Repost the item valuation if the stock is off. Suggested.
  - To import existing invoice numbers, use the data import tool. No setting change is needed. By design [#83700].
- **Escalate when:** the stock ledger and the sales order disagree after a repost, or a submitted document has a wrong amount.

### General ledger, trial balance and period closing (about 890 tickets)

- **Symptoms:** The trial balance or P&L does not match the stock or receivables report. A period closing voucher fails or will not cancel. A journal entry will not cancel. Opening rows show in the General Ledger.
- **Likely cause:** A date range misses the entries. Or a reposting did not finish. Or a period closing job failed to post the GL entries. Opening entries show by design.
- **Fix or steps:**
  - Check the date range first. A P&L with no income often has only one or two GL entries in the range. Suggested [#57076].
  - To cancel a posted journal entry, use the list view action. Suggested [#82888].
  - For a period closing voucher that fails to post GL entries, the fix is in a released version. Upgrade the site and retry. Suggested [#79483].
  - A period closing voucher that will not cancel is still open. Reopened [#77123].
  - Opening entries cannot be hidden in the General Ledger. There is no option to show a zero opening balance. By design [#58848].
  - Journal entry title is a hidden field by default. Use a custom field if the title must show. By design [#61000].
- **Escalate when:** a period is closed and the GL entries must change, or a closing voucher cannot be cancelled.

### Stock entries, transfers, batches and serial numbers (about 800 tickets)

- **Symptoms:** A stock entry will not cancel. A material transfer shows the wrong stock. A serial or batch cannot be selected. A negative value error appears on a manufacturing or repack entry. The stock adjustment account is used when the user expected the expense account.
- **Likely cause:** The item has no default expense account, so the stock adjustment account is used. A batch or serial bundle was used in a later document. A finished good rate is lower than a scrap rate, so the valuation is negative.
- **Fix or steps:**
  - To post to the expense account, set a default expense account on the Item. Then create a Material Issue. Suggested [#60551].
  - For a negative value on a manufacturing entry, compare the finished good rate with the scrap rate. The calculated basic rate can be negative. Suggested [#68042].
  - For a serial or batch that shows in use after a return or transfer, check the serial and batch bundle history before you change the status. Suggested [#70215].
  - For a stock entry that will not cancel, check for linked documents (a later transfer or consumption). Cancel those first. Suggested [#62253].
  - The "Make Serial No / Batch from Work Order" issue was fixed in a later release. Upgrade. Fixed [#80701].
  - Inventory dimensions in serial and batch bundles are on the roadmap for a later major version. Open [#59289].
- **Escalate when:** a stock entry cannot be cancelled after its linked documents are cancelled, or serial numbers are wrong across many documents.

### GST, e-invoice and e-way bill (about 800 tickets)

- **Symptoms:** An e-invoice or e-way bill fails with an API error, a wrong password message, or an inactive GSTIN error. An IRN does not show on the GST portal. A GSTR-1 or HSN report is missing rates or amounts. A cancelled e-invoice log shows as cancelled while the invoice is valid.
- **Likely cause:**
  - The India Compliance app is an old version.
  - The GST API has an outage, or the government side rejects the request.
  - The GST number is inactive or cancelled.
  - The e-invoice credentials are wrong or expired.
  - A bundled free API is using the wrong account.
- **Fix or steps:**
  - Update the India Compliance app to the latest version first. Many fixes are released there, not in ERPNext. Suggested [#57054, #57155, #71102].
  - If the site is on Frappe Cloud, the bundled India Compliance API is free. If the site is logged in to an India Compliance account, the calls use that account's credits. Log out of the India Compliance account to use the bundled API. Verified [#66676].
  - If the API fails with a wrong password, reset the GST API password and try again. Suggested [#60197, #59366].
  - If the GSTIN is inactive or cancelled, the e-invoice cannot be generated. Check the GSTIN status first [#57337].
  - An IRN older than two days cannot be fetched from the invoice. Fetch it from the GST returns portal instead. Suggested [#57150].
  - IRNs not showing on the GST portal are usually a portal delay or a different GSTIN. The site cannot fix that. Suggested [#59320].
  - If an e-way bill times out, check the e-Waybill Log before you retry. The bill may already have been created. Suggested [#59076].
  - E-way bill cancellation is limited by time. The app shows "Marked as Cancelled" for special cases only. By design [#60278].
  - Subcontracting inward (job work) e-way bills were fixed in a later India Compliance version. Upgrade. Fixed [#62456].
  - For user access to generate an e-way bill, the user needs Submit on Sales Invoice and Read and Print on e-Waybill Log. Suggested [#57598].
  - GSTR-1 Beta exports the whole report. Use the GST Sales Register Beta report for a section. By design [#57014].
- **Escalate when:** the GST portal or the e-invoice API is down for many users, or an IRN is already on the portal and the site shows a different state.

### Payments and bank reconciliation (about 720 tickets)

- **Symptoms:** Advance payment entries do not show in Payment Reconciliation. The Get Outstanding Invoices button is missing. A bank clearance differs by a small amount. A bank account is missing in Payment Entry. Exchange gain or loss entries appear after reconciliation. A bank statement will not upload.
- **Likely cause:**
  - The Get Outstanding Invoices button shows only when the paid amount is filled in.
  - The bank account is in the Chart of Accounts but not in the Bank Account list.
  - The advance was posted in a way that does not link to the invoice.
  - A reconciliation step or a version bug.
- **Fix or steps:**
  - Enter the paid amount on the Payment Entry first. Then click Get Outstanding Invoices. By design [#57138].
  - Create a Bank Account record for each bank account in the Chart of Accounts. Suggested [#58224].
  - For advance payment entries not appearing, check how the advance was created. Link it to the party and the company. Suggested [#58072].
  - For an exchange gain or loss entry created during reconciliation, update to a release that has the fix. Fixed in release [#56863].
  - An accounting dimension missing on a Payment Entry was fixed in a release. Upgrade. Fixed in release [#57468].
  - A reconciled journal entry that was cancelled and amended is still an open PR. Open [#57264].
  - For a small clearance difference, check the clearance date on the Payment Entry. The reply asked for another example. Unknown [#58290].
- **Escalate when:** a reconciled amount is wrong in the GL, or a bank clearance cannot be undone.

### Permissions and login (about 660 tickets)

- **Symptoms:** A user cannot see a document or cannot import it. A user cannot log in. A role does not show a workspace. Bank accounts from other parties are not visible to a user with a company bank account permission.
- **Likely cause:**
  - The role lacks the right on that DocType.
  - A User Permission restricts the user to a company or a document.
  - The password is wrong or the user is locked out.
  - The site was restored from a backup with a different encryption key.
  - The site plan does not include product support (see Known bugs and limits).
- **Fix or steps:**
  - To grant import rights, give the role Import on that DocType in Role Permission Manager. Suggested [#59305].
  - To limit a user to one document, pick the document name in User Permission. By design [#60613].
  - For a locked-out user, open the User document and reset the password. Suggested [#67560].
  - For a login or email error after a restore, copy the encryption key from the source site to the new site. Suggested [#70722, #70860].
  - A request to see a version log of Role Permission Manager changes was logged as a feature request. Unknown [#61242].
- **Escalate when:** the user is locked out of the site or the account. Account and site access must go to a person.

### Purchase orders, receipts and invoices (about 560 tickets)

- **Symptoms:** A project does not show on a Purchase Order. An intercompany purchase order fails at receipt. Cancelling a Purchase Receipt also cancels a Quality Inspection. The schedule date resets on save.
- **Likely cause:**
  - A release fixed the project filter.
  - An intercompany purchase order needs an internal supplier setup.
  - Cancel All cancels linked documents.
  - A regression in one version.
- **Fix or steps:**
  - For a project filter on a Purchase Order, upgrade to the release that fixed it. Suggested [#68175].
  - For an intercompany error about an internal supplier, this is standard. Set up the internal supplier for the company. By design [#58795].
  - Cancel All also cancels the linked Quality Inspection. Cancel the receipt without the linked inspection, or cancel the inspection first. By design [#81760].
  - A schedule date that resets on save was a duplicate of a known regression. Duplicate [#57864].
- **Escalate when:** an intercompany receipt fails after the internal supplier setup is correct.

### Reports showing wrong or missing data (about 530 tickets)

- **Symptoms:** A stock balance or stock ledger report shows a different value from the batch report. An opening balance does not match. A column is missing. A GST export ignores the filter.
- **Likely cause:**
  - A reposting did not finish.
  - A closing stock balance was not regenerated.
  - A date range or a column is hidden.
  - A bug in an older release.
- **Fix or steps:**
  - For stock balance mismatches, run a repost for the item. Verified in one case when the user reposted and the balances matched [#70583].
  - For a stock balance that does not match after a repost, use Regenerate Closing Stock Balance on the closing stock balance record. Verified [#56912].
  - For a column that is missing, use the Menu on the report, then Pick Columns. How to [#56963].
  - For stock balance value bugs, upgrade. The fix shipped in a release. Suggested [#57318].
- **Escalate when:** the stock ledger and the balance report still disagree after a repost and a regenerate.

### Upgrades and failed patches (about 410 tickets)

- **Symptoms:** A site upgrade fails during deploy. A patch fails with a traceback. The site shows a 500 error after an upgrade. A user cannot find the workspace in the new version. A v13 site cannot be created.
- **Likely cause:**
  - A patch in the new version fails on old data.
  - A framework fix did not reach the stable branch.
  - The version is no longer offered.
- **Fix or steps:**
  - Read the patch error in the Error Log. Check for a fix in a later release. A fix for a patch failure was raised as a PR. Open [#79433].
  - For a 500 error after creating a desktop icon, upgrade the framework to the release with the fix. Suggested [#57531].
  - For the v16 sidebar and workspace change, read the v16 release notes. By design [#59102].
  - Version 13 is no longer available on Frappe Cloud. Create the site on v15 or v16. By design [#65379].
  - A v16 upgrade that fails on a workstation validation needs a closer look. Unknown [#62430].
- **Escalate when:** a deploy fails, a patch fails on production data, or the site is stuck mid-migration. These need bench and database access.

### Email not sent or not received (about 350 tickets)

- **Symptoms:** A user does not get a notification or a password email. Email campaigns do not send. An SMTP connection fails. A test email works but a real one does not.
- **Likely cause:**
  - The Email Account is wrong.
  - The SMTP host only accepts known IP addresses.
  - An email campaign runs on a schedule, not right away.
  - A site on an old version has an email bug.
- **Fix or steps:**
  - Check the Email Account and the Email Queue. Look for failed messages and the error text. Suggested.
  - Email campaigns send after the days set in Send After on the Campaign Schedule. This is by design [#56953].
  - If the SMTP host is not reachable from the platform, the mail provider must allow the platform's IP range. The site cannot fix that. Suggested [#57883].
  - For an old site with email errors, update to a recent version. Suggested [#57109].
- **Escalate when:** all outgoing mail fails across the site, or a mail provider blocks the platform.

### Manufacturing: work orders, BOM and job cards (about 300 tickets)

- **Symptoms:** A work order will not submit or complete. "Document has been modified after you have opened it" appears. A job card schedule is wrong. A progress bar stays on after close. A BOM image does not show.
- **Likely cause:**
  - A custom script on the Work Order changes the document on save.
  - A release has a bug in completion or the progress bar.
  - Old records do not match the current logic.
- **Fix or steps:**
  - For "Document has been modified", disable the client and server scripts on the Work Order. Then submit again. If it works, the custom script is the cause. Suggested [#57161].
  - For a work order that will not complete, upgrade to the release with the fix. Fixed [#56826].
  - For a progress bar that stays after close, upgrade. Fixed [#61532].
  - For old records that fail, the cause may be in old data. Unknown [#56843].
- **Escalate when:** the fix needs a code change, or many work orders fail with the same error.

### Print formats (about 260 tickets)

- **Symptoms:** A print format shows an error. A PDF has the wrong page size. The print format editor has no sidebar. A custom report print format does not render.
- **Likely cause:**
  - The letterhead used in the print format has a problem.
  - A non-A4 page size needs wkhtmltopdf.
  - A framework bug in the print editor.
- **Fix or steps:**
  - Remove or update the letterhead used in the print format. Suggested [#56772].
  - For a non-A4 page size, install wkhtmltopdf on the server, or use a page size the default engine supports. Suggested [#58947].
  - For editor or rendering bugs, upgrade. These were fixed in releases. Fixed [#58052, #58244].
- **Escalate when:** a print format fails for all users after a release.

### Data import, export and timeouts (about 320 tickets)

- **Symptoms:** A data import stays Pending. A data import or export shows a 504 or Gateway Timeout. A large import over a long date range fails. An HTTP timeout setting does not help. A site is very slow. A site returns "Too many connections".
- **Likely cause:**
  - The request runs longer than the proxy allows.
  - The import file is too large.
  - An old version has a background job bug.
  - Too many connections on the database for the site.
- **Fix or steps:**
  - Split a large import or export into smaller date ranges or smaller files. Suggested [#59184].
  - For a data import stuck in Pending, update to the latest version and retry. Suggested [#58572].
  - For a GST calculation missing on a purchase invoice import, the file must include the tax columns. Suggested [#67006].
  - For a timeout that persists after a timeout setting change, the setting may not apply. The reply shows no timeout after the test. Upgrade. Suggested [#57983].
  - For "Too many connections" or a site that is down, the platform team fixes it. Fixed [#68528].
- **Escalate when:** an import fails after the file is split, or a site is down for more than a short time.

### Other recurring issues

- **HR and payroll (about 100 tickets):** An employee advance status did not update after a payment entry. Update ERPNext and HRMS to the release that has the fix. Suggested [#57186].
- **Custom scripts and fields (about 300 tickets):** A custom field or script breaks a form. Disable the custom script first, test, then fix the script. Suggested [#57161].
- **Naming rules:** A DocType naming rule fails when its prefix matches another DocType. The series prefix must be unique across DocTypes. Suggested [#69152].

## Known bugs and limits

- **Open:** Period closing voucher that will not cancel [#77123]. Reconciled journal entry amendment [#57264]. Bin stock value not restored on stock entry cancel. A PR was raised [#78876]. Patch log error on a v15 upgrade [#79433]. Intercompany purchase receipt on v16 [#61158].
- **Fixed in a release (upgrade needed):** Repost and stock balance bugs [#57318, #59957, #73972]. Period closing GL posting [#79483]. Exchange gain or loss after reconciliation [#56863]. Accounting dimension on Payment Entry [#57468]. India Compliance fixes [#57155, #57054, #62456, #71102]. Project filter on Purchase Order [#68175]. Print editor [#58052].
- **By design:**
  - Stock Reconciliation sets the stock to the counted quantity. It does not add to it [#76654].
  - FIFO costing changes older values when older entries are reposted [#75849].
  - Opening entries show in the General Ledger [#58848].
  - Get Outstanding Invoices needs a paid amount [#57138].
  - The accounting dimension does not copy into the tax table by default [#72160].
  - The item rate can reset to the price list on an exchange rate refresh [#58806].
  - E-way bill cancellation time limit [#60278].
  - GSTR-1 Beta exports the whole report [#57014].
  - Third-party apps need a private bench [#59105].
- **Plan limits:** Product support depends on the site plan. Replies state that a plan at a certain price level includes product support [#58145, #70524]. Check the plan before you promise support.
- **Not on the roadmap for this version:** Inventory dimensions in serial and batch bundles [#59289]. Bulk sending of invoices to customers [#57540].
- **Reopened:** Period closing voucher cancel [#77123].

## Hand off to a person

Do not handle these alone. Tell the user that a support person will take the request.

- **Billing and refunds:** invoices, charges, refunds, card failures, and plan changes. About 150 tickets (Billing and FC Invoice/Billing).
- **Account access:** password resets for a locked-out user, adding a user to a Frappe Cloud account, and access approvals. About 150 tickets. Access approval requests ("Frappe has requested access") need a person to approve.
- **Data recovery:** restores, backups, a missing encryption key, lost documents, or a repost on a closed financial year that changes past values.
- **Accounting decisions:** changes to closed periods, valuation corrections, or cancelling submitted entries in bulk. Only the user's accountant can decide these.
- **Security reports:** any report of a security issue, a data exposure, or a suspected breach. Do not discuss details. Route it to the security process.
- **Feature requests:** the assistant can say that a request exists or should go to GitHub. A person records it. About 420 tickets.
- **Platform outages:** site down, server down, or a region outage. These need the platform team.
- **Upgrade and deploy failures:** a failed bench group deploy, a patch failure on production data, or a stuck migration.

## Ask the user first

Collect these before you answer. Do not guess.

- ERPNext version and Frappe version. Check the Help or About page.
- Other apps and versions, mainly India Compliance and HRMS, when the issue is about GST or HR.
- Hosting: Frappe Cloud or self-hosted. For Frappe Cloud, the plan.
- The exact error text, including the traceback in the Error Log if there is one.
- The document type and document name where it fails, for example a Stock Entry or a Payment Entry.
- What changed: an upgrade, an import, a cancelled document, a new custom script, or a new item.
- The date range and the company used in the report.
- Whether the same thing happens for the Administrator user and for a normal user.
- Whether the problem is on one document or many.
- For a stock or GL issue: whether a period is closed and whether backdated entries exist.
- For a GST issue: the GSTIN status and whether the e-invoice credentials were changed recently.
- A screenshot or a short screen recording.
