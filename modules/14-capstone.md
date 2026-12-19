# Module 14 — Capstone

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-14%20Capstone-blue)
![Level](https://img.shields.io/badge/Level-Expert-red)
![Author](https://img.shields.io/badge/Author-UncleJS-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> One pass through Pack Cell B, from the Friday queue to a verified benefit and a closed item. Use the earlier modules as the checklist. This module is the order of work.

---

## Learning outcomes

By the end of this module you will be able to:

- Run the full loop in the app without skipping the check
- Start every title with Pack Cell B so every record can be found
- Say which status each record should hold at the end
- Name what you will still review a month later

[↑ Back to TOC](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. The loop](#1-the-loop)
- [2. Walk the case](#2-walk-the-case)
  - [See it](#see-it)
  - [Own it](#own-it)
  - [Explain it](#explain-it)
  - [Do it](#do-it)
  - [Check it](#check-it)
  - [Keep it](#keep-it)
- [3. End-state checklist](#3-end-state-checklist)
- [4. A month later](#4-a-month-later)
- [Exercises](#exercises)
  - [Exercise 14.1 — Put the records in order](#exercise-141--put-the-records-in-order)
  - [Exercise 14.2 — The check fails](#exercise-142--the-check-fails)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## 1. The loop

The course has followed one cell. The order is the practice:

```mermaid
flowchart LR
    A[Observe] --> B[Item] --> C[Cause and A3] --> D[Actions] --> E[Benefit and KPI] --> F[Audit and standard]
```

You can log a waste line before the item, or sketch the map before the A3. You cannot honestly close the item before the actual exists. The capstone is that constraint, applied to Northline with the same numbers as Module 01: on-time ship 86% versus 98%, repacks 7 per 100, Friday about double mid-week, two packers, one printer.

[↑ Back to TOC](#table-of-contents)

---

## 2. Walk the case

### See it

Stand at Pack Cell B on a Friday. Count parcels waiting at the printer. Note creased labels and wrong inserts separately.

In the app:

- **Waste**: one observation for waiting or overburden at the printer, one for defects if you saw repacks, one for unevenness if you have the weekly pattern. Area **Pack Cell B**. Description names the time of day. Assigned to Maya or Luis. Status Draft until the item exists, then link the item: the picker shows it as `#KZ-2026-0001 Pack Cell B late shipments`.
- **Value Stream**: map **Pack Cell B pack flow**, map state **Current State**, area Pack Cell B, owner Luis. Save the map with **Create Map**, then open it from the list. **Cycle Time** on the Print label node. The Friday wait and the parcel count on the printer queue node (Inventory / Buffer), not on the printer. A kaizen burst on the queue, labelled with the item's reference once the item exists. New links are **Push Arrow**. **Save** the canvas.

### Own it

- **Items**: title **Pack Cell B late shipments**, type **Problem / Defect**, category **Delivery**, priority **High**, impact **Significant**, likelihood **Almost Certain**. Assigned to Luis. Description holds 86%, 98%, 7 per 100, and the map's lead time. Save with **Create item**. The title needs at least 3 characters. It starts as **Draft**, the only status the create form offers.
- Finding it again: the item page shows its reference, such as **KZ-2026-0001**, before the title, and the **Ref** column shows it in **Items**. Later forms list the item by reference and title. Search **Items** for "Pack Cell B late" when you only remember the title.

After creation, the **Status** list offers only the next legal steps. Change it with **Edit → Status → Save changes**, one save at a time, and type the reason in **Reason / note** when it helps the next reader:

1. **Draft** while the facts are still being written.
2. **Submitted** when the item is ready for Luis.
3. **Under Review** while Luis checks the gap and the owner.
4. **Accepted** when the cell agrees to work on it.
5. **In Progress** when the actions start. Accepted cannot jump to Verified. Set In Progress before you treat the work as underway.

### Explain it

- **Root Cause**: linked to the item, method **5-Why**, lead analyst Luis, problem statement with the gap and the place, no countermeasure in the statement. The name needs 3 to 160 characters. The problem statement needs at least 10. It starts as **Draft**, the only choice. Save with **Create RCA**. Save a why chain that a packer recognises. Add fishbone factors, each with a category. Tick root cause on the Friday peak, the shared printer, or both, and be able to say which actions follow which tick. The app enforces the RCA status path, one step per save under **Edit → Status**: **Draft**, then **In Review** when the chain goes to the bench, then **Approved** after it has been read there, and before the event spends the roster. Only a manager or above can set Approved or Closed, so Luis makes that save. Approved fills Reviewed By and Reviewed At. The item page's **Root cause analyses** card now lists the record.
- **A3 Reports**: title **Pack Cell B late shipments A3**, owner Luis, linked item set. Create it as **Draft**; the form offers only Draft and In Review. Save with **Create A3**. The form has no event field. Name the event in Background. Fill current state, goal (98% and 2 per 100, no countermeasures in it), root cause summary, countermeasures, and implementation plan. Leave Results and Follow-up blank. Walk the status: **Draft**, then **In Review** when Maya can challenge the current state.
- **A3 sign-off, by Luis**: when the cell accepts the story, Luis sets the status to **Approved**, because only a manager or above can set Approved or Closed, and then presses **Approve** on the A3 page. The button records **Approved by** and **Approved at**. The status and the sign-off do not move each other, so he does both. Maya cannot do either.

### Do it

- **Actions** on the item: press **Add action** on the item's **Actions** card, so Linked Item is already filled. Save each with **Create action**. Each starts **Not Started** and moves to **In Progress** on the day it starts, each with a due date: Maya's five-shift tally, Luis's queue timing, Maya's insert-check trial, Luis's Friday cap with planning. Move the item to **In Progress** when the first action starts.
- **Kaizen Events**: **Pack Cell B Friday flow**, saved with **Create Event**, status **Planned** then **In Progress** on the start morning, area Pack Cell B, team Packing, dates set (the end date cannot be before the start date). Link the items on the event page: **Select item…**, then **Link**. Out of scope written in the description. The app will accept any event status. Still use Planned until the morning the team is on the bench.
- **5S Audits**: template **Pack Cell B weekly 5S**, saved with **Create Template**, with a question for the insert check and a question for a single insert bin. Each question needs at least 5 characters. Start the run with **Start audit run**, then **Score Run**. Add the bench photo on its question: JPG, PNG, or WebP, up to 5 MB each, from a workspace allowance of 500 MB. **Mark run as complete** starts unticked, so **Save Scores** keeps a draft while you are part way through. A completed run is final and cannot be re-scored. Tick it only when every question has a score, press **Save Scores**, and confirm. Open an item only for a question that failed.

### Check it

- **Benefits**: on the item, saved with **Create benefit**. **Quality Improvement** for repacks (baseline 7, target 2, unit repacks / 100) and **Other** for on-time percent (baseline 86, target 98, unit `% on time`). Numbers only in the value fields: the app refuses anything else. The unit goes in Unit. Set **Baseline measured on** to the week of the tally. Actual stays empty until the week after the change. Then Maya enters the real number with its **Actual measured on** date, and Luis checks the count and presses **Verify**. Only a manager or above sees **Verify**.
- **KPIs**: **Pack Cell B on-time ship**, higher is better, and **Pack Cell B repacks per 100**, lower is better. Save each with **Create KPI**. Area and team set. Entries for the baseline week and the week after, each added with **Log Entry**. Read the value and the date before you press it. If one is wrong, correct it with **Edit** on its row in the Entries list. Targets stay at 98 and 2.
- **Stats**: read Benefit Realisation (how many benefits have an actual and are verified), Waste Heatmap, and Actions Health before you call the event done.

If actuals moved and the cell accepts them, the item is already **In Progress**. Move it to **Verified**. Edit the A3 **Results** and **Follow-up**, then Luis sets the A3 to **Closed**. If the target is met and the new way is in use, move the item from **Verified** to **Closed**. Do not leave it at Verified: the dashboard still counts a Verified item as open. Set the event to **Complete**.

### Keep it

- The 5S question remains on the template.
- Luis opens **Dashboard** on shift start for overdue actions.
- Priya opens **Stats** weekly.
- The area, the team, and the users stay accurate.
- Nothing is archived unless it was a duplicate. Nothing is deleted. History on the item shows when each status changed, who changed it, and the reason when one was typed.

[↑ Back to TOC](#table-of-contents)

---

## 3. End-state checklist

| Record | Status or content at a successful end |
|---|---|
| Item Pack Cell B late shipments | Closed |
| Its actions | Complete, or Cancelled with the reason in **Reason / note** |
| Waste observations | Linked to the item |
| Benefit | Actual filled, badge Verified by Luis |
| KPI | At least two entries, baseline and after, each checked before it was logged |
| Root cause | Approved or Closed by Luis, reached through In Review, with a ticked root cause |
| A3 | Closed by Luis, Approved by Luis shown in Details, Results and Follow-up filled |
| Value-stream map | Current state saved; future state saved if the flow changed |
| Kaizen event | Complete, items linked |
| 5S template | Contains the new check |
| 5S run | Complete |

A gap in this table is a gap in the loop. Go to that module and finish the record before you treat the case as done.

[↑ Back to TOC](#table-of-contents)

---

## 4. A month later

Open the on-time KPI and the repack KPI. If the entries have drifted back toward 86 and 7, the standard did not hold. Create a new item. Do not reopen a closed item by editing history into a new problem. The app would not let you anyway: Closed has no next status. The closed item stays the record of the first attempt. The new item names it in the description by its reference and title, KZ-2026-0001 Pack Cell B late shipments, and the month it closed.

Read the latest 5S run. A full score with a bad KPI means the questions no longer match the work. Edit the guidance. A bad score with a stable KPI means the audit and the customer's result have come apart. Fix the questions or fix the bench, and say which in an item.

That month-later pass is kaizen. The app is useful because the first story is still there to compare.

[↑ Back to TOC](#table-of-contents)

---

## Exercises

### Exercise 14.1 — Put the records in order

Number these from 1 to 11 in the order you would first create or first complete them. Ties are allowed when two records are started together.

- Verify the benefit
- Save the current-state map
- Create the item in Draft
- Move the item through Submitted, Under Review, and Accepted
- Move the item to In Progress
- Link items on the kaizen event
- Approve the root-cause record
- Approve the A3
- Add actions
- Close the item
- Enter the KPI baseline

<details>
<summary>Answer</summary>

A sound order: save the current-state map and create the item in Draft together (see, then own). Enter the KPI baseline as soon as the 86% figure is agreed. Move the item through Submitted, Under Review, and Accepted. Move the root cause through In Review, and Luis approves it. Luis approves the A3 once the cell accepts the story, and before the event starts. Add actions, and move the item to In Progress when the first action starts. Link those items on the event before or as the event starts. Verify the benefit only after the actual exists. Close the item last, and only from Verified. Small swaps between the map and the draft item are fine. Skipping Under Review, or closing before verify, is not.

</details>

[↑ Back to TOC](#table-of-contents)

---

### Exercise 14.2 — The check fails

The week after the event, on-time ship is 90% and repacks are 6 per 100. Targets were 98 and 2. What do you type for actuals? Which statuses do you leave unchanged? What new action do you add?

<details>
<summary>Answer</summary>

Enter actual 90 and actual 6. Verify only if those counts are trusted as measurements. Leave the item **In Progress**. Leave the event **In Progress** or complete it only with follow-up that names the miss. Leave the A3 in **Approved** or **In Review** until Results states the miss. Luis keeps his **Approve** sign-off: the plan was accepted, and the result is what fell short. Add an action to find why the cap and the insert check did not move the numbers further, assigned to Luis, with a due date. Do not set the KPI targets down to 90 and 6.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Quiz

**1.** Which number is the baseline for on-time ship in this case?

<details>
<summary>Answer</summary>

86 percent.

</details>

**2.** Why does the closed item stay closed when the KPI slips a month later?

<details>
<summary>Answer</summary>

The closed item is the record of that attempt, and Closed has no next status in the app. A return of the problem is a new item that names the old one by its reference and title in the description.

</details>

**3.** What has to be true of the benefit before the item moves to Verified?

<details>
<summary>Answer</summary>

The actual is entered from a real count, and a manager, Luis here, has checked it and pressed **Verify** on the benefit. The item status Verified is the cell accepting that check. Then close the item, because Verified still counts as open.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Related modules

Every earlier module is in this pass. If a step felt thin, return to:

- [Module 03 — Improvement items](03-improvement-items.md)
- [Module 06 — Benefits](06-benefits.md)
- [Module 08 — 5S audits](08-five-s-audits.md)
- [Module 09 — Root cause](09-root-cause.md)
- [Module 10 — A3 reports](10-a3-reports.md)
- [Module 12 — Kaizen events](12-kaizen-events.md)
- [Module 13 — Governance and sustain](13-governance-and-sustain.md)

[↑ Back to TOC](#table-of-contents)

---

**Previous:** [Module 13 — Governance and sustain](13-governance-and-sustain.md)

[Course index](../README.md)

---

&copy; 2026 UncleJS &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
