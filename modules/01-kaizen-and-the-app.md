# Module 01 — Kaizen and the app

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-01%20Kaizen%20and%20the%20app-blue)
![Level](https://img.shields.io/badge/Level-Beginner-green)
![Author](https://img.shields.io/badge/Author-UncleJS-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> Change for the better is a way of working. The app is where that work stays visible: an owner, a status, and a result you can check.

---

## Learning outcomes

By the end of this module you will be able to:

- Say what kaizen asks of the people closest to the work
- Walk a problem through Plan, Do, Check, and Act
- Tell daily kaizen, a kaizen event, and kaikaku apart
- Point each part of that loop at a place in the app

[↑ Back to TOC](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. Change for the better](#1-change-for-the-better)
- [2. Two pillars that shape the app](#2-two-pillars-that-shape-the-app)
  - [Just-in-time](#just-in-time)
  - [Jidoka](#jidoka)
- [3. PDCA is the working loop](#3-pdca-is-the-working-loop)
- [4. Three sizes of change](#4-three-sizes-of-change)
- [5. Respect for people](#5-respect-for-people)
- [6. What the app refuses to hide](#6-what-the-app-refuses-to-hide)
- [Exercises](#exercises)
  - [Exercise 1.1 — Name the kind of change](#exercise-11--name-the-kind-of-change)
  - [Exercise 1.2 — Map Pack Cell B onto PDCA](#exercise-12--map-pack-cell-b-onto-pdca)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## 1. Change for the better

Kaizen is the habit of making the work better, again and again, from the place the work is done. That place is the gemba. For Northline, the gemba is Pack Cell B: the bench, the tape machine, the label printer, and the pile of parcels waiting for Friday.

A programme has a launch and a budget. Kaizen is quieter. When volume spikes, the cell still looks at why Friday overtime returned. The app supports that habit by giving every observation a name, an owner, and a next status. An idea that lives only in a chat thread has no owner and no check.

The in-app **TPS Guide** (`/guide`) tells the longer history. This course uses the ideas as soon as they have a screen.

[↑ Back to TOC](#table-of-contents)

---

## 2. Two pillars that shape the app

Toyota's system is often drawn as a house. The two pillars are just-in-time and jidoka. You do not need a factory to use them. Pack Cell B already shows both.

### Just-in-time

Just-in-time means the right work, at the time it is needed, in the quantity needed. A pile of parcels packed on Wednesday "to get ahead" feels helpful. It also hides a slow printer and a shared tape machine. When the pile is the plan, Friday's real demand arrives as a surprise.

In the app, queues and delays become waste observations and, later, a value-stream map. The map is where waiting time gets a number.

### Jidoka

Jidoka means stop when the work is wrong, and fix the cause before the next parcel repeats it. Opening seven parcels in every hundred to repack them is the cell already detecting a defect. If those parcels are simply redone and forgotten, the detection never becomes a cause.

In the app, that stop is an item of type **Problem / Defect**. Once it exists, the status path will not let an edit call it finished while it is still a guess. Verification comes after the work, and a benefit records whether the 7-in-100 moved.

[↑ Back to TOC](#table-of-contents)

---

## 3. PDCA is the working loop

PDCA is the engine: Plan, Do, Check, Act.

| Step | Question | Where it lives in the app |
|---|---|---|
| Plan | What is the gap, and what will we try? | Item, waste observation, root cause, A3 background and goal |
| Do | Who does which task, by when? | Actions, and the implementation plan on the A3 |
| Check | Did the number move? | Benefit actual value, KPI entry, audit score |
| Act | Do we keep the new way, or try again? | Item status **Verified** then **Closed**, A3 results and follow-up, an updated audit question |

Pack Cell B's plan starts as a sentence: on-time ship is 86% against a target of 98%, and 7 in 100 parcels are repacked. The do is a short list of actions with Maya or Luis as owner. The check is a benefit in "percent of parcels repacked" and a KPI for on-time ship. The act is closing the item only after the benefit is verified, and writing the new pack sequence where the cell can see it.

If the check fails, the item goes back to **In Progress**. That return is part of the loop. The item's History card records both status changes, with their times, the person who saved each one, and the reason if one was typed.

[↑ Back to TOC](#table-of-contents)

---

## 4. Three sizes of change

| Kind | What it looks like | How you record it |
|---|---|---|
| Daily kaizen | One person fixes one irritation this week | An item and one or two actions |
| Kaizen event | A team spends a few days on one flow | A kaizen event with dates, plus the items it will finish |
| Kaikaku | The flow itself is redesigned | A future-state value-stream map and an event large enough to install it |

Moving the label printer closer to the bench is daily kaizen. Spending three days on why Friday always breaks is an event. Rebuilding the cell so each packer has a printer and a levelled Monday-to-Friday load is kaikaku. All three still end as items with owners. The event and the map are how you group and see them.

[↑ Back to TOC](#table-of-contents)

---

## 5. Respect for people

Respect for people means Maya, who packs the parcels, is a source of the fix. Luis coordinates. Priya makes sure the workspace has areas, teams, and users so Maya can be assigned.

The app enforces a small version of that respect: **Assigned To** is required. A problem with no name is a problem the Friday shift will meet again. When you log Pack Cell B, assign Maya to the observation she can see, and Luis to the decisions only a cell lead can make.

[↑ Back to TOC](#table-of-contents)

---

## 6. What the app refuses to hide

The app is built so improvement stays measurable, owned, and traceable.

- Every item gets a reference such as `KZ-2026-0001`. It shows next to the title on the item page and in the **Ref** column on Items, so you can quote it in a meeting.
- A new item always starts as **Draft**. After that, status changes follow a set path. You cannot jump from **Draft** to **Closed**.
- Benefits hold a baseline and an actual, each with the date it was measured, and a target.
- History on the item shows when it changed, who changed it, and which fields moved, from old value to new. A status change can carry a reason.
- Archive keeps a record instead of deleting it.

Those rules are the course. The next modules are how you use each screen without breaking them.

[↑ Back to TOC](#table-of-contents)

---

## Exercises

### Exercise 1.1 — Name the kind of change

Classify each Northline note as daily kaizen, a kaizen event, or kaikaku. Write one sentence on why.

1. Maya coils the spare labels so the next packer can see the SKU.
2. Luis books the cell for Tuesday to Thursday to attack Friday overtime.
3. Priya proposes two pack stations, each with its own printer, and a levelled daily volume.

<details>
<summary>Answer</summary>

1. Daily kaizen. One person, one irritation, no redesign of the flow.
2. Kaizen event. A named block of days on one problem.
3. Kaikaku. The stations and the volume pattern are a new flow.

</details>

[↑ Back to TOC](#table-of-contents)

---

### Exercise 1.2 — Map Pack Cell B onto PDCA

Using 86% on-time and 7 repacks per 100 parcels, write one line for Plan, Do, Check, and Act. Name the app area you would open for each line: Items, Actions, Benefits, or KPIs.

<details>
<summary>Answer</summary>

- Plan — Items: problem "Pack Cell B late shipments", gap 86% vs 98% and 7/100 repacks.
- Do — Actions: tasks such as "Agree one insert check before the label prints", owner Maya or Luis, with a due date.
- Check — Benefits and KPIs: actual repack rate after the change, and an on-time-ship entry.
- Act — Items: move to Verified, then Closed, only if the actual moved toward the target. If it did not, return to In Progress.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Quiz

**1.** What does a required **Assigned To** protect?

<details>
<summary>Answer</summary>

It keeps the record from existing without a person who will move it. Accountability in the app is a name, not a team inbox.

</details>

**2.** Which PDCA step is a KPI entry?

<details>
<summary>Answer</summary>

Check. The entry says whether the measure moved after the change.

</details>

**3.** Why is a verified benefit required in spirit before you close an item?

<details>
<summary>Answer</summary>

Closing without a measured result records activity. The benefit is how you know the change was for the better.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Related modules

- [Module 03 — Improvement items](03-improvement-items.md) puts Plan on a record.
- [Module 04 — Actions](04-actions.md) is the Do step.
- [Module 06 — Benefits](06-benefits.md) and [Module 07 — KPIs and stats](07-kpis-and-stats.md) are the Check step.

[↑ Back to TOC](#table-of-contents)

---

**Next:** [Module 02 — Navigating the app](02-navigating-the-app.md)

[Course index](../README.md)

---

&copy; 2026 UncleJS &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
