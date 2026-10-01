# Module 04 — Actions

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-04%20Actions-blue)
![Level](https://img.shields.io/badge/Level-Beginner-green)
![Author](https://img.shields.io/badge/Author-UncleJs-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> An item says what is wrong. An action says who will do one piece of the fix, and by when. Overdue actions are the Do step made visible.

---

## Learning outcomes

By the end of this module you will be able to:

- Create an action linked to an item
- Move an action through Not Started, In Progress, Blocked, Complete, and Cancelled
- Use the dashboard to find overdue work
- Split one Pack Cell B item into actions the right people can finish

[↑ Back to index](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. An action is one promise](#1-an-action-is-one-promise)
- [2. Create an action](#2-create-an-action)
- [3. The status path](#3-the-status-path)
- [4. Overdue means the date has passed](#4-overdue-means-the-date-has-passed)
- [5. How many actions](#5-how-many-actions)
- [Exercises](#exercises)
  - [Exercise 4.1 — Three actions for one item](#exercise-41--three-actions-for-one-item)
  - [Exercise 4.2 — Blocked or cancelled](#exercise-42--blocked-or-cancelled)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## 1. An action is one promise

PDCA's Do step fails when the item description contains a paragraph of "we should". The app splits that paragraph into **Work Items → Actions**. Each action has its own owner, priority, due date, and status.

Link the action to the item. The new-action form requires **Linked Item**, so an action in this app always belongs to an improvement record. If you cannot name the item, create the item first.

Maya owns the actions she can do at the bench. Luis owns the actions that need a decision, a purchase, or time on the roster. Priya owns an action only when the workspace itself must change, such as adding a user. She does not own "watch the printer".

[↑ Back to index](#table-of-contents)

---

## 2. Create an action

Open **Actions**, then **New Action**.

| Field | Required | What to write |
|---|---|---|
| Title | Yes, at least 3 characters | A verb and an object: "Count repacks for five shifts" |
| Description | No | The done-looks-like test, in one or two sentences |
| Linked Item | Yes | Pack Cell B late shipments, shown with its reference |
| Status | Yes | Not Started, until someone begins |
| Priority | No | The same scale as items: Low, Medium, High, Critical |
| Due date | No | Set one. Without it, the action cannot become overdue, and the dashboard cannot nag |
| Assigned To | Yes | One active member of the workspace |

Save with **Create action**. A title shorter than 3 characters is rejected. A title such as "Help with Friday" cannot be finished. "Print Friday's insert list before the shift starts" can. The description states the evidence: a photo of the list on the bench, or a tally sheet attached in words.

The assignee must be an active member. If Maya is missing from the list, an admin adds her under **Users** before you save. Module 13 covers that setup.

[↑ Back to index](#table-of-contents)

---

## 3. The status path

Action statuses are separate from item statuses. The app allows only these moves:

| From | Allowed next |
|---|---|
| Not Started | In Progress, Cancelled |
| In Progress | Blocked, Complete, Cancelled |
| Blocked | In Progress, Cancelled |
| Complete | Nowhere |
| Cancelled | Nowhere |

**Blocked** means the owner started and then hit something they cannot clear alone: the label stock is on backorder, or Luis has not approved a second printer slot. Put the blocker in the description when you change the status, so the next reader sees it in history.

**Complete** means the promise was kept. It does not mean the item is solved. The item stays **In Progress** until the benefit is checked and the item moves to **Verified**.

**Cancelled** means the cell will not do this action. Cancel the action when the countermeasure changed. Leave it Complete when the work was done and later turned out to be the wrong bet. Those are different facts.

You cannot move a Complete action back to In Progress. If the work must be repeated, create a new action.

[↑ Back to index](#table-of-contents)

---

## 4. Overdue means the date has passed

**Dashboard** shows **Overdue Actions** as its own card and list. An action is overdue when its due date is before today's date in UTC and it is not finished. The clock time on the due date does not matter. A due date of today is not overdue yet. That signal is the cell's andon for improvement work: a promise has slipped.

Luis's morning pass:

1. Open **Dashboard**.
2. Read **Overdue Actions**.
3. Open the action.
4. Either move it to **Blocked** and name the blocker, or agree a new due date and say why in the description.

Changing the date without a sentence hides the slip. The history will show the new date. The description should say what changed in the cell.

The Actions list is the full set. Use it when you are clearing a week's work, not only the late ones.

[↑ Back to index](#table-of-contents)

---

## 5. How many actions

A useful item for Pack Cell B might carry three actions:

1. Maya tallies repacks for five shifts, split by wrong insert and damaged label.
2. Luis watches one Friday and notes how long parcels wait for the shared printer.
3. Maya trials a single insert check before the label prints, for one product family.

Each can be completed on its own. The item closes later, when the repack rate and the on-time rate have been entered as a benefit and a KPI. If you put all three promises in one action, the first finished task forces you to leave the action open, and the dashboard cannot tell done from not done.

[↑ Back to index](#table-of-contents)

---

## Exercises

### Exercise 4.1 — Three actions for one item

The item is **Pack Cell B late shipments**, status **Accepted**. Write three actions. For each, give title, assigned to, priority, a due date relative to "this Monday", and the starting status.

<details>
<summary>Answer</summary>

1. Title: Tally repacks for five shifts. Assigned to Maya Chen. Priority High. Due Friday this week. Status Not Started.
2. Title: Time the Friday printer queue. Assigned to Luis Ortega. Priority High. Due the coming Friday. Status Not Started.
3. Title: Trial an insert check before the label prints. Assigned to Maya Chen. Priority Medium. Due the following Wednesday. Status Not Started.

Wording can vary. Each action needs one owner, one finish line, and a due date.

</details>

[↑ Back to index](#table-of-contents)

---

### Exercise 4.2 — Blocked or cancelled

Maya's tally action is **In Progress**. The tally sheet was thrown out with the Friday waste paper. What status do you set, and what do you write? What do you do if Luis decides the tally is no longer needed because the cell will count from the printer log instead?

<details>
<summary>Answer</summary>

Set **Blocked** if Maya still owes the tally and cannot finish until the method is replaced. Write that the sheet was discarded and the next count needs a method. If Luis drops the tally because the printer log replaces it, set **Cancelled** and write that reason. Then create a new action for the printer-log count. Do not mark the lost tally Complete.

</details>

[↑ Back to index](#table-of-contents)

---

## Quiz

**1.** Can you save an action with no linked item?

<details>
<summary>Answer</summary>

No. Linked Item is required on the new-action form.

</details>

**2.** An action is Complete. Can you set it back to In Progress?

<details>
<summary>Answer</summary>

No. Complete has no next status. Create a new action if the work must be done again.

</details>

**3.** Why does a missing due date weaken the dashboard?

<details>
<summary>Answer</summary>

Overdue is a past due date on unfinished work. With no date, the action never appears on Overdue Actions.

</details>

[↑ Back to index](#table-of-contents)

---

## Related modules

- [Module 03 — Improvement items](03-improvement-items.md) is the parent record.
- [Module 07 — KPIs and stats](07-kpis-and-stats.md) includes action health on the Stats page.
- [Module 10 — A3 reports](10-a3-reports.md) writes the same promises as an implementation plan.

[↑ Back to index](#table-of-contents)

---

**Previous:** [Module 03 — Improvement items](03-improvement-items.md)

**Next:** [Module 05 — Waste](05-waste.md)

[Course index](../README.md)

---

&copy; 2026 UncleJs &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
