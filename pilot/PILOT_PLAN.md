# Measured Pilot Plan

A pilot proves a workflow works by measuring one real business **before** and **after**. One honest before/after number is the strongest thing you can put in an OpenWorks application. The form's main question is *"a real problem you solved with AI, and what changed."*

There are three ways to run it, depending on how much time you have:

| Pilot type | Time | Best for | How "before" is measured | How "after" is measured |
|---|---|---|---|---|
| **Same-day timing** | 2–3 hours | Anything that's a task: quotes, reconciliation, price checks, payroll, owner statements | Time the owner doing the task their usual way (or pull timestamps from past jobs) | Time the same task with the workflow, same day |
| **Records look-back** | 1–3 days | Error-finding workflows: invoice matching, freight audit, cash rec, pour variance | What their current process caught last month | What the workflow catches when it re-runs that same month |
| **4-week pilot** | 4 weeks | Outcome workflows: DSO, renewals, no-shows, prime cost, churn | Last 4 weeks from their records | The 4 weeks after go-live |

If you need results in a day or two, do a **same-day timing** or **records look-back** pilot. Both are real measurements.

---

## Step 1: Pick the business and workflow (30 min)

Good first pilots are people you already know who run an independent business: your electrical employer, a family member's shop, a restaurant you go to. Check eligibility (independent, U.S., not SaaS / VC- / PE-backed) with the `check_eligibility` tool.

Pick the workflow by asking one question: *"What do you do every week that you hate?"* Then match it:

| They say… | Run |
|---|---|
| "Quotes take forever" | 06 Trades Estimating |
| "Reconciling cash / deposits" | 11 Cash Reconciliation |
| "Checking supplier prices" | 09 Vendor Price Monitor |
| "People don't pay on time" | 03 Collections |
| "Trainer payroll / session packages" | 37 Gym & Trainer Ops |
| "Owner statements" (rentals) | 18 STR Revenue & Compliance |
| "Month-end books" | 02 Bookkeeping & Close |
| "We get billed wrong" | 07 PO / Invoice Match or 08 Freight Audit |

## Step 2: Get consent (10 min)

Before you touch any data, the owner signs [`CONSENT_FORM.md`](CONSENT_FORM.md) (print it or send it as a PDF). It covers:
- what data you'll use
- that nothing gets sent or changed without their approval
- whether you may publish the results with their business name or only as "a [type] in Hot Springs"

## Step 3: Pick 1–3 metrics and record the baseline (30–60 min)

Use the before/after table at the bottom of that workflow's `OWNER_GUIDE.md`. Write down **how** you measured, because you'll measure the same way afterward.

In ChatGPT or Claude (plugin installed):
```
Start a pilot for Smith Electric, an electrical contractor, using workflow "06 Trades Estimating".
Metrics: "hours from site visit to quote sent" (hours, lower is better), "quotes sent per week" (count, higher is better).
```
Then:
```
Record the pilot baseline: hours from site visit to quote sent = 26, quotes sent per week = 4.
How measured: last 10 quotes, site-visit calendar entry vs. quote email timestamp.
```
This calls `pilot_start` and `pilot_measure`. The numbers are saved in your local OpenWorks database. You can also fill in [`MEASUREMENT_SHEET.csv`](MEASUREMENT_SHEET.csv) by hand.

## Step 4: Set the workflow up with them (1–2 hours)

Follow the workflow's `OWNER_GUIDE.md` → **Quick start** → **Step-by-step setup**. Let the owner do the clicking. OpenWorks is about them being able to run it alone. Use their real data, read-only.

## Step 5: Measure "after" the same way

```
Record the pilot after: hours from site visit to quote sent = 3.5, quotes sent per week = 7.
How measured: last 10 quotes, site-visit calendar entry vs. quote email timestamp.
```

## Step 6: Get the report and a quote

```
Show the pilot report for pilot 1.
```
This calls `pilot_report` and returns a before/after table in markdown. Ask the owner for one or two sentences in their own words. If they ticked the publish box, record it:
```
Record pilot consent for pilot 1: yes, publish as "Smith Electric".
```

## Step 7: Put it in your portfolio

- Add the markdown report to `pilot/results/<business>.md` and link it at the top of the README.
- Use it as your answer to the application's "real problem you solved" question: problem → what you built → before → after → what the owner said.

---

## Rules that keep the results credible
- **Same method before and after.** If "before" came from email timestamps, "after" does too.
- **Don't round in your favor.** Report the median of several tasks, not your best one.
- **Say what it is:** one business, self-reported, short period. The report adds that note automatically.
- **Count the setup time** separately so the comparison is honest: "Setup took 90 minutes; each quote now takes 20 minutes instead of 2 hours."
- **No customer personal data** in the report. The tool only stores the metric numbers.
