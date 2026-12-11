---
title: "Frappe Insights"
slug: "frappe-insights"
source: "Frappe support helpdesk, HD Ticket records"
period_start: "2026-01-06"
period_end: "2026-12-04"
ticket_count: 74
summary: "Frappe Insights is the dashboard and query app. Users build queries, workbooks, charts, and dashboards on top of a site database or another data source such as PostgreSQL. Most tickets are about slow reports, permissions, deploy and version problems, and numbers that do not match ERPNext reports."
---

# Frappe Insights

Frappe Insights is the dashboard and query app. Users build queries, workbooks, charts, and dashboards on top of a site database or another data source such as PostgreSQL. Most tickets are about slow reports, permissions, deploy and version problems, and numbers that do not match ERPNext reports.

## Scope

- Period: 2026-01-01 to 2026-12-11.
- Tickets for this product: 74 (count from the digest).
- By type: To Validate 25, Bug 24, Feature Request 4, Performance 3, How to 3, Site Down 2, Functional Query 2, Deploy issues 2, Data Issue 2, no type 2, UI/UX 1, Service Request 1, Server Down 1, Internal 1, Customization 1.
- By status: Closed 65, Replied 4, Resolved 4, Awaiting Approval 1.
- Cluster counts below are approximate. They come from keyword matches, and the clusters overlap.

## Common problems

### 1. Slow reports, "Server is busy", and high server use (about 15 tickets)

Symptoms: Reports or dashboards do not load. The message "Server is busy. Please try again in a few seconds." shows on every report. The site feels slow, and Insights uses a lot of server compute.

Likely cause: Insights queues requests. It shows the busy message to protect site work when many requests wait (#74467). Long queries run on the main database. Circular references between queries stop the loads (#59310).

Fix or steps:
- Ask the user to reduce the number of charts on one dashboard, and to add filters (#74467). Suggested.
- Remove circular query references, where query A uses B and B uses A. Suggested: the agent named the circular reference as the cause, with a fix in the next update (#59310).
- For long-running queries, the agent suggested moving to v3 and enabling the datastore option for them (#57596). Suggested.
- If the whole server is slow, the agent raised the memory limit in one case (#78257). Hand off the server work.

Escalate when: The site is slow for all users, or the replica database is slow (#64773). Hand off.

### 2. Install, deploy, update, and v2 to v3 migration (about 15 tickets)

Symptoms: The deploy fails at the Insights step. A "Page Not Found" error appears after install. The site does not run after an install. The Insights icon is missing in the workspace. An uninstall job stays pending. A v2 dashboard does not move to v3.

Likely cause: An old Insights version is on the bench group (#62042, #67589). The install step did not create the icon (#73921). Old settings left on a site block dashboards after a migration (#78587). An uninstall job got stuck (#83609).

Fix or steps:
- Update Insights to the latest release. A permission fix was released in v3.2.30 (#59194). A Postgres fix was in v3.10.1 (#68456). Suggested.
- When you deploy, select the Insights app in the deploy. If it is not selected, the old version is kept (#77128). Suggested.
- For a missing icon, the agent recreated it (#73921). Suggested.
- For a v2 to v3 move, remove old settings left on the site before you retry (#78587). Suggested: the agent removed the old settings and asked the user to check the public link (#78587).
- For a stuck uninstall, a person has to clear the job (#83609). A person cleared the stuck job in one case (#83609).

Escalate when: A deploy fails on a live site, a migration is large, or an uninstall job is stuck.

### 3. Permissions, sharing, and what users can see (about 10 tickets)

Symptoms: Users see data they should not. A shared dashboard shows its layout but no data. The share option does not work. A workbook owner without an admin role cannot share. A public dashboard shows a permission error.

Likely cause: Some Insights data source paths do not apply user permissions. Row-level rules from permission_query_conditions are not used in the data source view and the query builder (#75528, #75539). A company-based user permission was ignored (#66383). Sharing needs a role on the owner (#75658). A shared dashboard needs read access to the underlying doctype (#84290).

Fix or steps:
- Check Insights Settings for "Apply User Permissions". Some paths still ignore it (#75539). Unknown fix in the digest.
- For a shared dashboard with no data, check the user's read permission on the doctype (#84290). Suggested.
- For share errors, check that the owner has the Insights Admin or System Manager role (#75658). Suggested.
- For a public dashboard that does not load, old settings may block it (#78587). Suggested.

Escalate when: Any data is seen across users or companies that should be hidden. Treat it as a security issue and send it to a person at once.

### 4. Database connections (PostgreSQL, SSL, TLS) (about 7 tickets)

Symptoms: The connection test fails with a DataSourceConnectionError. An SSL or TLS certificate check fails. The Postgres driver is missing.

Likely cause: An old Insights version (#68456, fixed in v3.10.1). A missing Postgres dependency (#70852). The certificate check fails for the database (#76770). A TLS error on the database connection (#74093).

Fix or steps:
- Update Insights to the latest release (#68456). Suggested.
- For missing dependencies, install the Postgres driver on the bench, then deploy (#70852). Suggested.
- For an SSL or TLS error, check the certificate settings of the data source (#76770, #74093). Unknown fix in the digest.

Escalate when: The connection still fails after the update, or the database belongs to a customer and needs their admin.

### 5. Numbers, fiscal year, currency, and mismatch with ERPNext reports (about 10 tickets)

Symptoms: Totals do not match the ERPNext report. Fiscal year view shows calendar months. The currency is wrong. Lakhs and crores format is not available.

Likely cause: The fiscal year start is not set in Insights Settings (#70423). A stock balance with no transactions gave a 10 lakh difference (#80735). The currency is set on the first dashboard set-up and then locked (#62817). The lakhs and crores format is a feature request (#81046).

Fix or steps:
- Set the fiscal year start in Insights Settings. Verified: the agent confirmed the fiscal year view worked after this was set (#70423).
- For a mismatch, compare the source report and the Insights chart row by row. Look for stock or ledger rows with odd balances. The agent found a 10 lakh gap this way (#80735).
- For currency, the value locks after the first set. Change the default in System Settings (#62817). By design.
- For lakhs and crores format, it is a feature request (#81046, #81591).

Escalate when: The numbers still differ after the source data checks, or the ERPNext report itself looks wrong. Send that to a finance or ERPNext person.

### 6. Export, filters, and dashboard dropdowns (about 5 tickets)

Symptoms: Excel export shows numbers as text (#64032). A "Not Set" filter does nothing (#67610, resolved). A dashboard filter dropdown returns a 500 error when a chart column has no values (#76378).

Likely cause: Export format bug (#64032). Filter bugs fixed in later releases (#67610). An empty column breaks the dropdown (#76378).

Fix or steps:
- Update Insights to the latest release. Suggested.
- If the dropdown still gives a 500 error, check that the linked chart column has at least one value. Suggested.

Escalate when: The 500 error stays after the update.

## Known bugs and limits

- The "Server is busy" message appears when the request queue is full. By design (#74467).
- Some data source paths ignore user permissions (#75528, #75539). Open.
- A shared dashboard can show no data when read access is set (#84290). Replied.
- Drill-down counts only. Sum and average are not available (#70625). Feature request.
- Year, quarter, and month date hierarchies with dropdown filters (#80511). Feature request.
- Time zone conversion for datetime columns (#76218). Feature request.
- Lakhs and crores number format (#81046). Feature request.
- Combining many workbooks into one dashboard is not confirmed in the digest (#69395). Unknown.

## Hand off to a person

- v2 to v3 migration of dashboards, queries, and charts (#62955, #64719, #78587).
- Requests to downgrade the Insights app (#75212).
- Replica database performance, database indexes, and performance schema changes (#59660, #60002, #64773).
- Any permission leak across users or companies.
- Billing, plan, and support contract questions.
- Feature requests.
- Disputes about accounting numbers that need a finance check.
- Site down or server compute problems.

## Ask the user first

- Insights version (v2 or v3) and the Insights app version on the bench.
- ERPNext or Frappe Framework version.
- Frappe Cloud or self-hosted.
- The data source type: site database, PostgreSQL, or another source. Do not ask for or write connection details.
- The report or dashboard name, and the exact error text.
- Whether "Apply User Permissions" is turned on in Insights Settings.
- When the problem started: after an update, an install, a migration, or a data change.
- Rough size: the number of charts on the dashboard and the number of rows in the query.
