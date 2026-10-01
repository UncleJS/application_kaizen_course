# Module 07 — KPIs and stats

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-07%20KPIs%20and%20stats-blue)
![Level](https://img.shields.io/badge/Level-Intermediate-yellow)
![Author](https://img.shields.io/badge/Author-UncleJs-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> A benefit records one improvement. A KPI records the measure every week, whether or not an item is open. Dashboard and Stats tell you whether the system is keeping up.

Before Area and Team show Pack Cell B and Packing, Priya creates them. The short setup is in [Module 02](02-navigating-the-app.md). [Module 13](13-governance-and-sustain.md) is the full lesson.

---

## Learning outcomes

By the end of this module you will be able to:

- Define a KPI with a direction, a unit, a baseline, and a target
- Add an entry without editing the target
- Choose a leading measure and a lagging measure for Pack Cell B
- Read Dashboard and Stats as two different questions

[↑ Back to index](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. Why a KPI is not a benefit](#1-why-a-kpi-is-not-a-benefit)
- [2. Create a KPI](#2-create-a-kpi)
- [3. Entries](#3-entries)
- [4. Leading and lagging](#4-leading-and-lagging)
- [5. Dashboard](#5-dashboard)
- [6. Stats](#6-stats)
- [Exercises](#exercises)
  - [Exercise 7.1 — Define on-time ship](#exercise-71--define-on-time-ship)
  - [Exercise 7.2 — Which chart answers this](#exercise-72--which-chart-answers-this)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## 1. Why a KPI is not a benefit

A benefit hangs on one item and has one baseline, one target, and one actual. A KPI hangs on the area or the team and collects many dated values. The on-time ship rate should be a KPI even in a quiet month when no item is open. The benefit on **Pack Cell B late shipments** is the check of that particular change. The KPI is the chart you still look at in three months.

Both can use 86 as the starting point and 98 as the aim. They answer different questions. The benefit asks "did this item work?" The KPI asks "how is the cell doing this week?"

[↑ Back to index](#table-of-contents)

---

## 2. Create a KPI

Open **Performance → KPIs**, then create one. Save with **Create KPI**. The name needs at least 2 characters.

| Field | Required | Pack Cell B on-time example |
|---|---|---|
| Name | Yes | Pack Cell B on-time ship |
| Description | No | Parcels shipped on the promised day, divided by parcels due, for Pack Cell B |
| Assigned To | Yes | Luis Ortega |
| Direction | No | Lower is Better would be wrong here. Choose **Higher is Better** |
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

Create a second KPI, **Pack Cell B repacks per 100**, direction **Lower is Better**, baseline 7, target 2, same area and team.

The target on the KPI is the ongoing standard. Change it when the cell adopts a new standard. Do not change it to match a bad week.

[↑ Back to index](#table-of-contents)

---

## 3. Entries

Open the KPI and add an entry. The entry form is small:

| Field | Required | What it is |
|---|---|---|
| Value | Yes | This period's number, in the same unit as the KPI |
| Recorded At | No | When the number applies. Set the shift or the week ending |
| Note | No | What was included, or why the week was odd |

Enter 86 as the first value if that month is your baseline, with a note "last full month, before the insert check". After the trial, enter the new week as a new value. Leave the KPI's baseline and target where they are.

Entries stay. If a number was wrong, add a correcting note on a new entry or edit while the entry is still the live record. Do not recycle one entry forever. The point of the list is the sequence.

[↑ Back to index](#table-of-contents)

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

[↑ Back to index](#table-of-contents)

---

## 5. Dashboard

**Overview → Dashboard** is today's board:

| Card or section | Question it answers |
|---|---|
| My open items | What is still on me? |
| Overdue actions | Which promises slipped? The due date is before today's UTC date, and the action is not finished |
| Open by type | Are we logging problems, ideas, or incidents? |
| Active kaizen events | How many events are not archived? Planned, In Progress, Complete, and Cancelled all count. Open the event to read its status |
| My Items | The same open items, as a list |
| Overdue Actions | The same late promises, with due dates |
| Items by Status | How the backlog sits across Draft, In Progress, Closed, and the rest |
| Team Workload | Open items per person. The title says team. The rows are people |
| Upcoming Due | Items due today or within the following 14 days |
| Recent Activity | The latest saves in the workspace |

A red due date is the improvement system's signal to stop and look, in the same spirit as jidoka: the abnormal state should be obvious.

Use the dashboard at the start of the shift. It will not show the on-time percentage. That number is the KPI entry.

[↑ Back to index](#table-of-contents)

---

## 6. Stats

**Overview → Stats** is the workspace picture:

| Section | What you learn |
|---|---|
| Item Pipeline (opened vs closed) | Whether items are being finished or only opened |
| Benefit Realisation (target vs actual) | Whether checks were recorded |
| RCA Themes | Which cause categories keep appearing |
| Waste Heatmap | Which waste types dominate |
| Actions Health | Whether tasks complete, block, or age |
| 5S Score Trend | Whether the workplace standard is holding |
| Ownership Health (top owners) | Whether the work sits with a few people |

Priya reads pipeline and ownership once a week. Luis reads waste, actions, and the 5S trend with the cell. A rising opened-vs-closed gap means the cell is better at noticing than at finishing. That is a management problem, and it belongs in a conversation, not in a new KPI with a softer target.

[↑ Back to index](#table-of-contents)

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
- Note: Last full month, before the insert-check trial. Recorded At set to that month's end.

</details>

[↑ Back to index](#table-of-contents)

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
2. Stats → Benefit Realisation.
3. Stats → Waste Heatmap.
4. The KPI **Pack Cell B on-time ship**, as a new entry. Stats does not replace the entry.

</details>

[↑ Back to index](#table-of-contents)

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

Dashboard.

</details>

[↑ Back to index](#table-of-contents)

---

## Related modules

- [Module 06 — Benefits](06-benefits.md) is the one-time check on an item.
- [Module 08 — 5S audits](08-five-s-audits.md) feeds the 5S score trend.
- [Module 02 — Navigating the app](02-navigating-the-app.md) places both pages in Overview.

[↑ Back to index](#table-of-contents)

---

**Previous:** [Module 06 — Benefits](06-benefits.md)

**Next:** [Module 08 — 5S audits](08-five-s-audits.md)

[Course index](../README.md)

---

&copy; 2026 UncleJs &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
