# Module 03 — Improvement items

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-03%20Improvement%20items-blue)
![Level](https://img.shields.io/badge/Level-Beginner-green)
![Author](https://img.shields.io/badge/Author-UncleJs-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> An item is one improvement, with a type, an owner, and a status the app will actually allow. Pack Cell B's late shipments start here.

---

## Learning outcomes

By the end of this module you will be able to:

- Choose an item type and a category that match the facts
- Create an item with the required fields
- Move a status only along the allowed path
- Read the reference number and the history

[↑ Back to index](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. What an item is](#1-what-an-item-is)
- [2. Types and categories](#2-types-and-categories)
- [3. Create the Pack Cell B item](#3-create-the-pack-cell-b-item)
- [4. The status path](#4-the-status-path)
  - [Side paths](#side-paths)
- [5. Priority, impact, and likelihood](#5-priority-impact-and-likelihood)
- [6. Reference, history, and archive](#6-reference-history-and-archive)
- [Exercises](#exercises)
  - [Exercise 3.1 — Fill the form](#exercise-31--fill-the-form)
  - [Exercise 3.2 — Which status is legal](#exercise-32--which-status-is-legal)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## 1. What an item is

Open **Work Items → Items**, then **New Item**. An item is the backlog card for one idea, problem, or incident. Actions, benefits, a root-cause record, an A3, a waste observation, and a kaizen event can all point back at it.

The people closest to the work create items. Maya can do that as a contributor. A viewer can open the list and the record, and cannot save a new one.

Write the title so a stranger can find it in a list. For this course, start titles with **Pack Cell B**.

[↑ Back to index](#table-of-contents)

---

## 2. Types and categories

**Type** is required. The built-in types are:

| Type | Use it when |
|---|---|
| Improvement Idea | Someone sees a better way and the cell is not yet failing a target |
| Problem / Defect | A measure or a customer outcome is already wrong |
| Incident | Something happened once and needs a record: an injury, a spill, a stop |
| Near Miss | It almost happened |
| Kaizen Event | You are marking work that belongs to a burst (the event itself is created under Kaizen Events) |
| Suggestion | A proposal that still needs a sponsor |
| Improvement Project | The change is large enough to need several actions and a longer due date |

Pack Cell B's 86% on-time rate is a **Problem / Defect**. Maya's idea to coil spare labels, before anyone has missed a shipment because of it, is an **Improvement Idea**.

**Category** is optional and answers "which result does this touch?" The built-in categories include Quality, Safety, Delivery, Cost, People / Morale, Environment, Compliance, Capacity, and Process Design. Late shipments are **Delivery**. Repacks are **Quality**. Friday overtime that exhausts the cell is also **People / Morale**. Pick the category that matches the sentence in the description. You can raise a second item if a second result needs its own owner.

[↑ Back to index](#table-of-contents)

---

## 3. Create the Pack Cell B item

On **New Item**, the form is **Item details**.

| Field | Required | Pack Cell B example |
|---|---|---|
| Title | Yes, at least 3 characters | Pack Cell B late shipments |
| Description | No, and you should still fill it | On-time ship 86% vs target 98%. 7 in 100 parcels repacked for a wrong insert or a damaged label. Friday volume about double mid-week. |
| Type | Yes | Problem / Defect |
| Category | No | Delivery |
| Status | Yes | Draft, until the facts are complete |
| Priority | No | High |
| Impact | No | Significant |
| Likelihood | No | Almost Certain, because it is already happening every week |
| Due date | No | The date Luis wants a verified result |
| Assigned To | Yes | Luis Ortega, because he can clear the path; Maya stays owner of the actions she will perform |

Save with **Create item**. A title shorter than 3 characters is rejected. The list then shows the item. Open it to see the description, any benefits, and the history.

The description is where you put the place. The item form does not ask for an area or a team. Areas and teams show up on kaizen events, KPIs, value-stream maps, and audit templates. Name Pack Cell B in the title and the description so filters and people can find it.

[↑ Back to index](#table-of-contents)

---

## 4. The status path

The app stores a fixed set of next statuses. If you pick a status that is not allowed from the current one, the save is rejected. Learn the main line first:

**Draft → Submitted → Under Review → Accepted → In Progress → Verified → Closed**

| Status | Meaning for Pack Cell B |
|---|---|
| Draft | Maya or Luis is still writing the facts |
| Submitted | The item is ready for the cell lead to look at |
| Under Review | Luis is checking the gap and the owner |
| Accepted | The cell will work on it |
| In Progress | Actions are underway |
| Verified | The benefit or the KPI shows the change held |
| Closed | The new way is the way the cell works now |

Move one step at a time. Draft cannot become Closed in one edit.

### Side paths

| From | You may also move to |
|---|---|
| Draft | Rejected |
| Submitted | Rejected, On Hold |
| Under Review | Rejected, On Hold |
| Accepted | On Hold, Rejected |
| In Progress | On Hold |
| Verified | In Progress, if the check failed and the cell must try again |
| Rejected | Submitted, when the item is rewritten and offered again |
| On Hold | Submitted, In Progress, or Rejected |
| Closed | Nowhere. A closed item stays closed |

**On Hold** is for a real pause, such as waiting on a printer part. **Rejected** is for an item the cell will not do. Say why in the description or the history will show a status change with no reason a later reader can use.

[↑ Back to index](#table-of-contents)

---

## 5. Priority, impact, and likelihood

These three fields are how the list can be sorted when the cell has more items than time.

| Field | Choices, low to high |
|---|---|
| Priority | Low, Medium, High, Critical |
| Impact | Negligible, Minor, Moderate, Significant, Major, Critical |
| Likelihood | Rare, Unlikely, Possible, Likely, Almost Certain |

Priority is how soon the cell will act. Impact is how bad the gap is. Likelihood is how often it shows up. A Friday miss that happens every week is High, Significant, and Almost Certain. A one-off scuffed carton that still shipped is Low, Minor, and Unlikely.

When both Impact and Likelihood are set, the form shows **Risk score**. The score is the impact's place on its list times the likelihood's place on its list. Both lists run from low to high, starting at 1. Significant is 4th and Almost Certain is 5th, so Pack Cell B's score is 20. The score is a sort key. It does not change the status path.

[↑ Back to index](#table-of-contents)

---

## 6. Reference, history, and archive

On save, the app assigns a reference unique inside the workspace, shaped like `KZ-2026-0001`. The next number counts every item created in that workspace that year, including archived ones. Later screens that link an item show that reference next to the title. Quote it when you talk about the work outside the app.

The item page includes a **History** card. Each save can appear there as an insert, an update, a status change, or an assignment. Use it when someone asks when the item moved to In Progress.

**Archive** is on the item for managers and above. Archiving is the retirement path. The record remains, and an archived item cannot be updated. Use archive for a duplicate. Use **Closed** for a problem that was actually solved.

[↑ Back to index](#table-of-contents)

---

## Exercises

### Exercise 3.1 — Fill the form

Write the field values you would submit for the repack problem as its own item, separate from late shipments. Include title, type, category, status, priority, impact, likelihood, assigned to, and two sentences of description. Use the course numbers.

<details>
<summary>Answer</summary>

- Title: Pack Cell B repacks
- Type: Problem / Defect
- Category: Quality
- Status: Draft
- Priority: High
- Impact: Significant
- Likelihood: Almost Certain
- Assigned To: Luis Ortega
- Description: 7 in every 100 parcels are opened and repacked because the insert is wrong or the label is damaged. The cell shares one label printer between two packers.

</details>

[↑ Back to index](#table-of-contents)

---

### Exercise 3.2 — Which status is legal

The item is **In Progress**. Which of these saves will the app accept?

1. Verified
2. Closed
3. On Hold
4. Draft

<details>
<summary>Answer</summary>

1. Yes. In Progress may go to Verified.
2. No. Closed is only reached from Verified.
3. Yes. In Progress may go to On Hold.
4. No. Draft is not a next status from In Progress.

</details>

[↑ Back to index](#table-of-contents)

---

## Quiz

**1.** What does the reference `KZ-2026-0007` tell you?

<details>
<summary>Answer</summary>

It is the seventh item reference issued in that workspace in 2026. Archived items from that year still count. It is unique inside the workspace and is how other screens label the item.

</details>

**2.** When do you use Rejected, and how does the item get back into the flow?

<details>
<summary>Answer</summary>

Use Rejected when the cell will not do the item. From Rejected the allowed next status is Submitted, after the item has been rewritten.

</details>

**3.** Who can archive an item, and when is archive the wrong button?

<details>
<summary>Answer</summary>

Managers and above can archive. Archive is wrong when the problem was solved. That ending is Verified, then Closed.

</details>

[↑ Back to index](#table-of-contents)

---

## Related modules

- [Module 04 — Actions](04-actions.md) hangs tasks on the item.
- [Module 05 — Waste](05-waste.md) links an observation to the item.
- [Module 06 — Benefits](06-benefits.md) is what you need before Verified is honest.

[↑ Back to index](#table-of-contents)

---

**Previous:** [Module 02 — Navigating the app](02-navigating-the-app.md)

**Next:** [Module 04 — Actions](04-actions.md)

[Course index](../README.md)

---

&copy; 2026 UncleJs &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
