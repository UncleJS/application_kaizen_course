# Module 07 — KPIs and stats

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-07%20KPIs%20and%20stats-blue)
![Level](https://img.shields.io/badge/Level-Intermediate-yellow)
![Author](https://img.shields.io/badge/Author-UncleJS-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> A benefit records one improvement. A KPI records the measure every week, whether or not an item is open. Dashboard and Stats tell you whether the system is keeping up.

Before Area and Team show Pack Cell B and Packing, Priya creates them. The short setup is in [Module 02](02-navigating-the-app.md). [Module 13](13-governance-and-sustain.md) is the full lesson.

---

## Learning outcomes

By the end of this module you will be able to:

- Define a KPI with a direction, a unit, a baseline, and a target
- Add an entry without editing the target, and correct or archive an entry that is wrong
- Read the trend chart on the KPI Dashboard
- Choose a leading measure and a lagging measure for Pack Cell B
- Read Dashboard and Stats as two different questions, and know what each card leaves out

[↑ Back to TOC](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. Why a KPI is not a benefit](#1-why-a-kpi-is-not-a-benefit)
- [2. Create a KPI](#2-create-a-kpi)
- [3. Entries and the trend chart](#3-entries-and-the-trend-chart)
  - [Read the trend chart](#read-the-trend-chart)
  - [Correct or archive an entry](#correct-or-archive-an-entry)
- [4. Leading and lagging](#4-leading-and-lagging)
- [5. Dashboard](#5-dashboard)
- [6. Stats](#6-stats)
  - [Reading Benefit Realisation](#reading-benefit-realisation)
- [Exercises](#exercises)
  - [Exercise 7.1 — Define on-time ship](#exercise-71--define-on-time-ship)
  - [Exercise 7.2 — Which chart answers this](#exercise-72--which-chart-answers-this)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## 1. Why a KPI is not a benefit

A benefit hangs on one item and has one baseline, one target, and one actual. A KPI hangs on the area or the team and collects many dated values. The on-time ship rate should be a KPI even in a quiet month when no item is open. The benefit on **Pack Cell B late shipments** is the check of that particular change. The KPI is the chart you still look at in three months.

Both can use 86 as the starting point and 98 as the aim. They answer different questions. The benefit asks "did this item work?" The KPI asks "how is the cell doing this week?"

[↑ Back to TOC](#table-of-contents)

---

## 2. Create a KPI

Open **Performance → KPIs**. The page is titled **KPI Dashboard**. Press **New KPI**, fill the form, and save with **Create KPI**. The name needs at least 2 characters.

| Field | Required | Pack Cell B on-time example |
|---|---|---|
| Name | Yes | Pack Cell B on-time ship |
| Description | No | Parcels shipped on the promised day, divided by parcels due, for Pack Cell B |
| Assigned To | Yes | Luis Ortega |
| Direction | No | Lower is Better would be wrong here. Choose **Higher is Better**. If you leave it blank, the app saves Higher is Better |
| Unit | No | % |
| Target Value | No | 98 |
| Baseline Value | No | 86 |
| Area | No | Pack Cell B, after Priya has created that area |
| Team | No | Packing, after the team exists |

Direction is the rule for "good":

| Direction | The number should | Pack Cell B example |
|---|---|---|
| Higher is Better | Rise | On-time percent, audit score |
| Lower is Better | Fall | Repacks per 100, hours of Friday overtime, minutes waiting at the printer |

Create a second KPI, **Pack Cell B repacks per 100**, direction **Lower is Better**, baseline 7, target 2, same area and team. Here you must pick the direction. A blank Direction would save it as Higher is Better, which is wrong for repacks.

The target on the KPI is the ongoing standard. Change it when the cell adopts a new standard. Do not change it to match a bad week.

[↑ Back to TOC](#table-of-contents)

---

## 3. Entries and the trend chart

There is no separate page for one KPI. Everything happens on the **KPI Dashboard**:

1. Click a KPI's row in the table. A trend chart panel opens beside it, with the KPI's name, unit, and direction at the top.
2. Press **Log Entry** at the bottom of the panel. The **⋯** menu at the end of each row has **Log Entry** too.
3. Fill the **Log KPI Entry** form and press **Log Entry**.

The entry form is small:

| Field | Required | What it is |
|---|---|---|
| Value | Yes | This period's number, in the same unit as the KPI. Numbers only |
| Recorded At | No | The date the number applies to, as `yyyy-MM-dd`. It starts at today. It is a date only, with no time |
| Note | No | What was included, which shift it covers, or why the week was odd |

Recorded At holds a date, not a shift. If the cell logs the early and late shifts separately, put the shift in the Note: "Late shift." The note shows under the entry in the **Entries** list below the chart. It does not appear on the chart line itself.

Enter 86 as the first value if that month is your baseline, with Recorded At set to the month's last day and the note "last full month, before the insert check". After the trial, enter the new week as a new value. Leave the KPI's baseline and target where they are.

Read the value and the date once more before you press **Log Entry**. A wrong entry can be corrected, as the next section shows, but the chart is wrong until someone does.

### Read the trend chart

The panel draws one line through the entries, oldest on the left. The x-axis is **Recorded At**. A dashed line labelled **Target** shows the KPI's target value, when the KPI has one. The baseline is not drawn. Read it from the **Baseline** column in the table.

Under the chart, the **Entries** list shows each entry's date, value, and note, newest first. The chart and the list show 25 entries at a time, the newest 25 first. Use the pager under the list to step back to older entries.

Read it with the direction in mind:

- **Higher is Better** (on-time %): you want the line to climb to the Target line and stay on or above it.
- **Lower is Better** (repacks per 100): you want the line to fall to the Target line and stay on or below it.

One point on the wrong side of the line is a week to ask about. Several points in a row on the wrong side mean the standard is not holding.

[↑ Back to TOC](#table-of-contents)

---

### Correct or archive an entry

Each row in the **Entries** list has two buttons:

| Button | Who sees it | What it does |
|---|---|---|
| **Edit** | Contributors and above | Opens the row in place: value, Recorded At date, and note. **Save** keeps the change, **Cancel** drops it. The value must be a number and the date `yyyy-MM-dd` |
| **Archive** | Managers and above | Asks **Archive the entry from yyyy-MM-dd?**, then removes the entry from the list and the chart. The entry is kept in the database, not deleted |

Say Maya logs 68 for the week ending 2026-10-16 when the tally said 86. She corrects it herself:

1. Click the KPI's row to open the panel.
2. Find the 2026-10-16 row in **Entries** and press **Edit**.
3. Change the value to 86. Add to the note: "Corrected from 68, a typing error."
4. Press **Save**. The chart redraws with 86.

If someone else changed the entry after the list loaded, the save is refused with **This entry was changed by someone else**. The list reloads. Press **Edit** again and redo the change.

Use **Archive** for an entry that should not be there at all, such as a week logged twice. Do not archive a bad week to make the line look better, and do not log a balancing number. The point of the series is the true sequence.

[↑ Back to TOC](#table-of-contents)

---

## 4. Leading and lagging

A lagging measure tells you the outcome after the customer has felt it. On-time ship is lagging. A leading measure moves earlier, while you can still react.

| Measure | Kind | Direction |
|---|---|---|
| On-time ship % | Lagging | Higher is Better |
| Repacks per 100 | Lagging, and faster than the monthly ship rate | Lower is Better |
| Minutes of printer queue on Friday | Leading | Lower is Better |
| Share of parcels with the insert check done | Leading | Higher is Better |

Pick one lagging KPI the customer would recognise, and one leading KPI the Friday shift can see before the truck leaves. Two is enough for Pack Cell B. A board of fifteen KPIs is a board nobody updates.

Safety, quality, delivery, cost, and people (often called SQDCP) are a useful check that you did not measure only cost. The app's item categories use those words. Your KPI names should use them too, so a delivery item and a delivery KPI are obviously about the same result.

> **From the TPS Guide.** Open **TPS Guide** in the sidebar for the ideas behind these measures.
>
> - **Takt time** is available time divided by customer demand. Chapter 2, *The Two Pillars: Just-In-Time and Jidoka*, explains it. Pack Cell B's Friday takt is much shorter than Wednesday's, and that gap is the mura from [Module 05](05-waste.md). The app has no takt field. If you track it, make it a KPI.
> - **Poka-yoke** is mistake-proofing, also in chapter 2. A leading KPI like "share of parcels with the insert check done" measures a check people must remember. A poka-yoke, such as a scanner that will not print the label until the insert is scanned, makes the check impossible to skip. Then the KPI can retire.
> - **Hoshin kanri** links team KPIs to the organisation's goals. Chapter 9, *KPIs and Measurement for Lean*, covers it. In the app, a KPI has no parent KPI, so the link lives in the KPI's name and description, and in the conversation.
>
> Chapter 9's "In the Application" notes say the same as this module: KPIs have no SQDCP category or review cadence field, so put the SQDCP word in the KPI name or description and agree the review cadence with the team. Entries can be corrected or archived, never hard-deleted.

[↑ Back to TOC](#table-of-contents)

---

## 5. Dashboard

The sidebar labels and the page titles differ. Look for the title on the page:

| Sidebar | Page title |
|---|---|
| Overview → Dashboard | **Overview** |
| Overview → Stats | **Stats Dashboard** |
| Performance → KPIs | **KPI Dashboard** |

**Overview → Dashboard** is today's board:

| Card or section | Question it answers |
|---|---|
| My open items | What is still on me? It counts items assigned to you that are not **Closed**. Verified and Rejected items still count |
| Overdue actions | Which promises slipped? The due date is before today's UTC date, and the action is still open: not **Complete** and not **Cancelled** |
| Open by type | How many items are open in the whole workspace? Despite the title, it is one total of every type, not a split. Click it to open Items |
| Active kaizen events | How many events are not archived? Planned, In Progress, Complete, and Cancelled all count. Open the event to read its status |
| My Items | The same open items, as a list |
| Overdue Actions | The same late promises, with due dates |
| Items by Status | How the backlog sits across Draft, In Progress, Closed, and the rest |
| Team Workload | Open items per person. The title says team. The rows are people |
| Upcoming Due | Items due today or within the following 14 days. Anything due later does not show |
| Recent Activity | The latest saves in the workspace |

Two habits keep these counts honest:

- **Finish the item's path.** A **Verified** item still counts as open. Move it to **Closed** once the new way is standard work. A **Rejected** item also counts as open until it is closed. When the decision not to do it is final, move it from Rejected to **Closed**, with the reason in **Reason / note** ([Module 03](03-improvement-items.md)).
- **Set the status the work really has.** When an action will not be done, set it to **Cancelled** rather than leaving it Not Started with a stale date. A cancelled action leaves the overdue count at once ([Module 04](04-actions.md)). Archive stays for duplicates and tests.

A red due date is the improvement system's signal to stop and look, in the same spirit as jidoka: the abnormal state should be obvious. The app paints a past due date red only on open work: never on a Complete or Cancelled action, or on a Closed or Rejected item. That only works if the statuses are true, which is why the two habits matter.

Use the dashboard at the start of the shift. It will not show the on-time percentage. That number is the KPI entry.

[↑ Back to TOC](#table-of-contents)

---

## 6. Stats

**Overview → Stats** opens the **Stats Dashboard**, the workspace picture. The selector at the top sets the window: **Last 30 days**, **Last 90 days** (the default), **Last 180 days**, or **Last 365 days**. Set it before you read. Most sections count only records from inside the window.

| Section | What you learn | Window |
|---|---|---|
| Item Pipeline (opened vs closed) | Whether items are being finished or only opened, per month | Items opened, and items closed, in the window |
| Benefit Realisation (per type and unit) | A table, one row per benefit type and unit, with counts and sums. Read the section below | Benefits created in the window |
| RCA Themes | Which cause categories keep appearing | Fishbone factors saved in the window |
| Waste Heatmap | Which waste types dominate | Observations with an Observed Date in the window |
| Actions Health | Four numbers: **Open**, **Overdue**, **Closed**, and **Cancelled**. There is no blocked count | Open and Overdue are today's counts. Closed counts actions completed in the window. Cancelled counts cancelled actions last saved in the window |
| 5S Score Trend | Whether the workplace standard is holding, as the monthly average score in percent | Runs completed in the window |
| Ownership Health (top owners) | Whether the work sits with a few people | Today's open items, no window |

Actions Health does not show blocked work. A **Blocked** action counts as Open, or as Overdue once its due date passes. A cancelled action is never Open or Overdue; it is in the **Cancelled** count. To see what is blocked, open **Work Items → Actions** and click the **Status** header to sort, so the blocked rows sit together. The sort covers the whole list, not only one page ([Module 02](02-navigating-the-app.md#4-lists-saves-and-your-session)).

Priya reads pipeline and ownership once a week. Luis reads waste, actions, and the 5S trend with the cell. A rising opened-vs-closed gap means the cell is better at noticing than at finishing. That is a management problem, and it belongs in a conversation, not in a new KPI with a softer target.

### Reading Benefit Realisation

The section is a table with one row for each benefit type and unit, such as **Quality Improvement** with `repacks / 100`. Benefits of one type with different units get separate rows, so `% on time` and `hrs/week` under **Other** are never added together. A benefit with no unit sits in a row marked **no unit**.

| Column | What it counts |
|---|---|
| Type, Unit | The row's benefit type and unit |
| Benefits | Benefits of that type and unit created in the window |
| With actual | How many of them have an actual |
| Verified | How many a manager has verified |
| Target, Actual | The sum of targets and the sum of actuals, over the benefits in the row that have both. "—" when none has both |

Read it from left to right. **With actual** lower than **Benefits** means results are still missing. **Verified** lower than **With actual** means numbers are waiting for Luis's sign-off. The table cannot tell you:

- **Which benefits have no actual.** It counts them. To find them, open **Work Items → Benefits** and look for a blank **Actual** column ([Module 06](06-benefits.md)).
- **Whether the result is good.** It ignores direction. For repacks per 100, target 2 and actual 3 shows an actual above the target. On a lower-is-better measure, that is a miss.
- **When the result happened.** It picks benefits by the date they were created, not by **Actual measured on**. A benefit created last year drops out of a 90-day window even if its actual came in yesterday.

Use the table to ask "are we recording and checking results?", then open the benefits themselves for the answer.

[↑ Back to TOC](#table-of-contents)

---

## Exercises

### Exercise 7.1 — Define on-time ship

Write the KPI fields for on-time ship, and the first entry. Include direction, unit, baseline, target, area, assignee, entry value, and a note.

<details>
<summary>Answer</summary>

- Name: Pack Cell B on-time ship
- Direction: Higher is Better
- Unit: %
- Baseline Value: 86
- Target Value: 98
- Area: Pack Cell B
- Assigned To: Luis Ortega
- First entry value: 86
- Recorded At: the last day of that month, for example 2026-09-30
- Note: Last full month, before the insert-check trial.
- Check the value and the date before you press **Log Entry**. A contributor can correct the entry later with **Edit** in the Entries list, but the chart is wrong until then.

</details>

[↑ Back to TOC](#table-of-contents)

---

### Exercise 7.2 — Which chart answers this

Name the page and the section or card.

1. Maya wants her late actions before the shift.
2. Priya wants to know if benefits have actuals.
3. Luis wants the waste types from the last month in one view.
4. The cell wants this week's on-time number written down.

<details>
<summary>Answer</summary>

1. Dashboard → Overdue Actions.
2. **Work Items → Benefits**, where a blank **Actual** column shows each benefit still waiting. Stats → Benefit Realisation gives the count per type and unit (**Benefits** against **With actual**), but not which benefits are missing.
3. Stats → Waste Heatmap, with the window set to **Last 30 days**. The default 90 days would mix in two older months.
4. The KPI **Pack Cell B on-time ship**: click its row on the KPI Dashboard, then **Log Entry**. Stats does not replace the entry.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Quiz

**1.** When do you choose Lower is Better?

<details>
<summary>Answer</summary>

When a smaller number is the improvement, such as repacks per 100 or minutes of queue.

</details>

**2.** What is the difference between a KPI baseline and a KPI entry?

<details>
<summary>Answer</summary>

The baseline is the reference value stored on the KPI. An entry is one dated measurement in the series.

</details>

**3.** Which page is the daily board?

<details>
<summary>Answer</summary>

Dashboard. Its page title is **Overview**.

</details>

**4.** Maya logged 68 instead of 86. How does the cell fix it?

<details>
<summary>Answer</summary>

Maya opens the KPI panel, presses **Edit** on the 68 entry in the **Entries** list, changes the value to 86, notes the correction, and presses **Save**. She does not need a manager. Archive is for an entry that should not exist at all, such as a duplicate.

</details>

**5.** Luis cancels an action whose due date passed last week. Where does it show on Dashboard and on Stats?

<details>
<summary>Answer</summary>

It leaves the **Overdue actions** card and the **Overdue Actions** list as soon as he saves, because a cancelled action is never overdue. On Stats, Actions Health counts it under **Cancelled** while the window covers the day he saved it.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Related modules

- [Module 06 — Benefits](06-benefits.md) is the one-time check on an item.
- [Module 08 — 5S audits](08-five-s-audits.md) feeds the 5S score trend.
- [Module 02 — Navigating the app](02-navigating-the-app.md) places both pages in Overview.

[↑ Back to TOC](#table-of-contents)

---

**Previous:** [Module 06 — Benefits](06-benefits.md)

**Next:** [Module 08 — 5S audits](08-five-s-audits.md)

[Course index](../README.md)

---

&copy; 2026 UncleJS &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
