# Module 04 — Actions

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-04%20Actions-blue)
![Level](https://img.shields.io/badge/Level-Beginner-green)
![Author](https://img.shields.io/badge/Author-UncleJS-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> An item says what is wrong. An action says who will do one piece of the fix, and by when. Overdue actions are the Do step made visible.

---

## Learning outcomes

By the end of this module you will be able to:

- Create an action linked to an item
- Move an action through Not Started, In Progress, Blocked, Complete, and Cancelled
- Use the dashboard and the Overdue filter to find late work
- Split one Pack Cell B item into actions the right people can finish

[↑ Back to TOC](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. An action is one promise](#1-an-action-is-one-promise)
- [2. Create an action](#2-create-an-action)
- [3. The status path](#3-the-status-path)
  - [Change the status](#change-the-status)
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

Link the action to the item. The new-action form requires **Linked Item**, so an action in this app always belongs to an improvement record. If you cannot name the item, create the item first. The edit form has no Linked Item field, so pick the right item when you create the action.

The item page lists its actions in the **Actions** card, with each one's status and due date. **Add action** on that card opens New Action with the item already picked. On **Actions**, the **All items** filter next to the search box narrows the list to one item. The action page links back to its item as **KZ-2026-0001 — Pack Cell B late shipments**.

This course still starts each action title with the item's words, such as "Pack Cell B late shipments: time the Friday printer queue". The Dashboard's **Overdue Actions** list shows only the action title, so the prefix tells Luis which problem a late action belongs to.

Maya owns the actions she can do at the bench. Luis owns the actions that need a decision, a purchase, or time on the roster. Priya owns an action only when the workspace itself must change, such as adding a user. She does not own "watch the printer".

[↑ Back to TOC](#table-of-contents)

---

## 2. Create an action

Open **Actions**, then **New Action**.

| Field | Required | What to write |
|---|---|---|
| Title | Yes, at least 3 characters | The item's words, then a verb and an object: "Pack Cell B repacks: count repacks for five shifts" |
| Description | No | The done-looks-like test, in one or two sentences |
| Linked Item | Yes | Pack Cell B late shipments. The list shows the reference and the title, such as `KZ-2026-0001 Pack Cell B late shipments`. **Add action** on the item page fills this in for you |
| Status | Yes | Not Started. It is the only choice: every new action starts as Not Started |
| Priority | No | The same list as items: Critical, High, Medium, Low |
| Due date | No | Set one. Without it, the action cannot become overdue, and the dashboard cannot nag |
| Assigned To | Yes | One active member of the workspace |

Save with **Create action**. A title shorter than 3 characters is rejected. A title such as "Help with Friday" cannot be finished. "Print Friday's insert list before the shift starts" can. The description states the evidence: a photo of the list on the bench, or a tally sheet attached in words.

The assignee must be an active member. If Maya is missing from the list, an admin adds her under **Users** before you save. Module 13 covers that setup.

[↑ Back to TOC](#table-of-contents)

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

**Blocked** means the owner started and then hit something they cannot clear alone: the label stock is on backorder, or Luis has not approved a second printer slot.

When you change an action's status, a **Reason / note** box appears. The note is saved with the status change in the app's audit log. The action page has no History card, though, so nobody reading the action sees it there. Keep the description as the record people read: add a dated line whenever something changes, such as "2026-12-14 Blocked: label stock on backorder, due 2026-12-18" or "2026-12-16 Due date moved from 2026-12-12 to 2026-12-19: printer part late". Add to the description; do not overwrite the earlier lines.

**Complete** means the promise was kept. It does not mean the item is solved. The item stays **In Progress** until the benefit is checked and the item moves to **Verified**.

**Cancelled** means the cell will not do this action. Cancel the action when the countermeasure changed. Leave it Complete when the work was done and later turned out to be the wrong bet. Those are different facts.

You cannot move a Complete action back to In Progress. If the work must be repeated, create a new action.

### Change the status

1. Open the action from **Actions**, or from the **Actions** card on its item.
2. Press **Edit**.
3. Open **Status**. The list holds the current status and the statuses the table allows next, nothing else. A Not Started action cannot go straight to Complete: move it to In Progress first.
4. Type the reason in **Reason / note**, such as "Label stock on backorder".
5. Add a dated line to the description, then press **Save changes**.

The form saves the other fields first, then the status. If the status part fails, for example because someone changed the action a moment before you, the form reads **Details saved, but the status change failed**. Your other edits are kept. Open the action again, check its status, and repeat the change.

[↑ Back to TOC](#table-of-contents)

---

## 4. Overdue means the date has passed

**Dashboard** shows **Overdue actions** as a card and **Overdue Actions** as a list. An action is overdue when its due date is before today's date in UTC and it is still open: not **Complete** and not **Cancelled**. The clock time on the due date does not matter. A due date of today is not overdue yet. That signal is the cell's andon for improvement work: a promise has slipped.

Complete and Cancelled both stop the clock. A cancelled action leaves the overdue count as soon as it is saved, whatever its due date. A **Blocked** action is still open, so it stays overdue until someone agrees a new date or the blocker clears.

Three ways to the late work:

| Where | What you do |
|---|---|
| Dashboard **Overdue actions** card | Click the card. Actions opens with the **Overdue** box ticked |
| Dashboard **Overdue Actions** list | Click one action to open it |
| **Actions** page | Tick **Overdue** next to the search box |

Luis's morning pass:

1. Open **Dashboard**.
2. Click the **Overdue actions** card.
3. Open each action.
4. Either move it to **Blocked** and name the blocker, or agree a new due date. Either way, add a dated line to the description that says what changed in the cell.

Changing the date without a sentence hides the slip. Actions keep no history, so the old date is gone once you save unless the description records it.

Untick **Overdue** to see the full set. Use it when you are clearing a week's work, not only the late ones. The list shows status and priority by name, such as **Not Started** and **High**, and the **Assigned** column shows the person's name. A past due date shows red only on an open action, never on a Complete or Cancelled one. To see one item's actions, pick it in the **All items** filter, or open the item and read its **Actions** card.

[↑ Back to TOC](#table-of-contents)

---

## 5. How many actions

A useful item for Pack Cell B might carry three actions:

1. Maya tallies repacks for five shifts, split by wrong insert and damaged label.
2. Luis watches one Friday and notes how long parcels wait for the shared printer.
3. Maya trials a single insert check before the label prints, for one product family.

Each title starts with **Pack Cell B late shipments:** so the three read clearly on Dashboard, where the item is not shown. The item's **Actions** card lists all three.

Each can be completed on its own. The item closes later, when the repack rate and the on-time rate have been entered as a benefit and a KPI. If you put all three promises in one action, the first finished task forces you to leave the action open, and the dashboard cannot tell done from not done.

[↑ Back to TOC](#table-of-contents)

---

## Exercises

### Exercise 4.1 — Three actions for one item

The item is **Pack Cell B late shipments**, status **Accepted**. Write three actions. For each, give title, assigned to, priority, a due date relative to "this Monday", and the starting status.

<details>
<summary>Answer</summary>

1. Title: Pack Cell B late shipments: tally repacks for five shifts. Assigned to Maya Chen. Priority High. Due Friday this week. Status Not Started.
2. Title: Pack Cell B late shipments: time the Friday printer queue. Assigned to Luis Ortega. Priority High. Due the coming Friday. Status Not Started.
3. Title: Pack Cell B late shipments: trial an insert check before the label prints. Assigned to Maya Chen. Priority Medium. Due the following Wednesday. Status Not Started.

Wording can vary. Each action needs one owner, one finish line, a due date, and the item's words in the title.

</details>

[↑ Back to TOC](#table-of-contents)

---

### Exercise 4.2 — Blocked or cancelled

Maya's tally action is **In Progress**. The tally sheet was thrown out with the Friday waste paper. What status do you set, and what do you write? What do you do if Luis decides the tally is no longer needed because the cell will count from the printer log instead?

<details>
<summary>Answer</summary>

Set **Blocked** if Maya still owes the tally and cannot finish until the method is replaced. Write that the sheet was discarded and the next count needs a method. If Luis drops the tally because the printer log replaces it, set **Cancelled** and type that reason in **Reason / note**, with a dated line in the description. A cancelled action is no longer overdue, so the due date can stay as it was. Then create a new action for the printer-log count with **Add action** on the item. Do not mark the lost tally Complete.

</details>

[↑ Back to TOC](#table-of-contents)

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

Overdue is a past due date on an action that is still open, neither Complete nor Cancelled. With no date, the action never appears on Overdue Actions.

</details>

**4.** Luis cancels an action whose due date passed last week. Does it stay on the overdue count, and what should he write?

<details>
<summary>Answer</summary>

No. A Cancelled action is never overdue, so it leaves Overdue Actions as soon as he saves. Stats counts it under **Cancelled** in Actions Health. He types why in **Reason / note** and adds a dated line to the description, because the action page shows the description, not the note.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Related modules

- [Module 03 — Improvement items](03-improvement-items.md) is the parent record.
- [Module 07 — KPIs and stats](07-kpis-and-stats.md) includes action health on the Stats page.
- [Module 10 — A3 reports](10-a3-reports.md) writes the same promises as an implementation plan.

[↑ Back to TOC](#table-of-contents)

---

**Previous:** [Module 03 — Improvement items](03-improvement-items.md)

**Next:** [Module 05 — Waste](05-waste.md)

[Course index](../README.md)

---

&copy; 2026 UncleJS &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
