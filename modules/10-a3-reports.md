# Module 10 — A3 reports

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-10%20A3%20reports-blue)
![Level](https://img.shields.io/badge/Level-Advanced-orange)
![Author](https://img.shields.io/badge/Author-UncleJS-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> An A3 is the thinking, kept to one story: what is true now, what cause you accept, what you will do, and what the numbers did.

---

## Learning outcomes

By the end of this module you will be able to:

- Fill the A3 sections in the order the story reads
- Link the report to the Pack Cell B item
- Tell the Approved status apart from the Approve sign-off
- Add results and follow-up after the check
- Print the report, and use it as a coaching conversation

[↑ Back to TOC](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. A story, not a form](#1-a-story-not-a-form)
- [2. Create the report](#2-create-the-report)
  - [Approve sign-off](#approve-sign-off)
- [3. The left side, then the right side](#3-the-left-side-then-the-right-side)
- [4. Results and follow-up](#4-results-and-follow-up)
- [5. Coaching and print](#5-coaching-and-print)
- [Exercises](#exercises)
  - [Exercise 10.1 — Draft the goal](#exercise-101--draft-the-goal)
  - [Exercise 10.2 — Implementation that matches the actions](#exercise-102--implementation-that-matches-the-actions)
- [Quiz](#quiz)
- [TPS Guide note](#tps-guide-note)
- [Related modules](#related-modules)

---

## 1. A story, not a form

An A3 is named for a paper size. The constraint that matters is the single story. Anyone who was not at the bench should be able to read background, current state, goal, cause, countermeasure, plan, result, and follow-up without a second document.

Open **Analysis → A3 Reports**. The report can stand alone, and it should still be linked to the item so the actions, the benefit, and the cause stay on one problem. The create form has **Linked Item** and no event field. When the report is the record of a burst, name the event in Background.

[↑ Back to TOC](#table-of-contents)

---

## 2. Create the report

Open **New A3** and save with **Create A3**. The form includes:

| Field | Required | When you fill it |
|---|---|---|
| Title | Yes, at least 3 characters | Pack Cell B late shipments A3 |
| Status | Yes | Draft, or In Review if the story is ready for challenge. These are the only two choices |
| Owner | Yes | Luis Ortega |
| Linked Item | No | `#KZ-2026-0001 Pack Cell B late shipments` |
| Background | No | Why this matters to the customer and the cell |
| Current State | No | What you saw, with numbers |
| Goal / Target Condition | No | The numbers you will accept as success |
| Root Cause Summary | No | The approved cause, in a few lines |
| Countermeasures | No | The changes, not the slogans |
| Implementation Plan | No | Who does what by when |

Start the title with the item's title. The A3 list's search looks at titles only, so a clear title makes the report easy to find. The item page also lists it: its **A3 reports** card shows every A3 linked to the item, and **View all** opens **A3 Reports** filtered to that item.

The A3 fields are not the eight sections the TPS Guide describes. The app has no separate Problem Statement field. Write the problem statement as the last line of **Current State**. **Results** and **Follow-up** together are the guide's last section.

**Results** and **Follow-up** are on the edit page. Leave them until Check has happened. Writing a result on day one is a wish.

A3 statuses follow the same idea as root cause: **Draft → In Review → Approved → Closed**. Create the report as **Draft**. Move to **In Review** when the story is ready for Maya to challenge. **Approved** means the cell will work the plan. **Closed** means results and follow-up are written and the item has been verified or the report is filed as the record of the attempt.

Change the status on the edit page. The app checks one rule here: only a Manager or above can move a report to **Approved** or **Closed**. Maya, a Contributor, does not see those two in her **Status** list. If the save is sent anyway, the app refuses it with "Insufficient permissions". Every other move is free: the app will save Draft straight after Closed, and it will let Luis save Closed with an empty Results section. Follow the sequence anyway, so a Closed report is one that has Results.

A new report can start only as Draft or In Review, so Approved and Closed are always a manager's decision.

[↑ Back to TOC](#table-of-contents)

### Approve sign-off

Approval has a second part, separate from the status. On the A3 page, a Manager or above sees an **Approve** button. Pressing it records **Approved by** and **Approved at** in Details: the person who pressed it, and the time. The app fills both. Nobody can type them. When a report is approved, the button reads **Unapprove**, which clears both again. Contributors and Viewers do not see either button.

The sign-off and the status do not move each other. Pressing **Approve** does not change the status, and setting the status to Approved does not fill Approved by.

For Pack Cell B, "accepted" means both: Luis sets the status to **Approved** and presses **Approve**. A report with only one of the two is half signed. If the story changes after approval, Luis presses **Unapprove**, moves the status back to **In Review**, and signs again when the cell agrees.

[↑ Back to TOC](#table-of-contents)

---

## 3. The left side, then the right side

Read the sections as a left-to-right story. Current reality first.

**Background.** The business reason, short.

> Northline's promise is on-time ship. Pack Cell B is the cell missing it. Repacks add labour on the same parcels.

**Current State.** Facts from the bench and the KPI. No countermeasure yet. End with the problem statement, because the app has no field of its own for it.

> On-time ship 86% versus 98%. Repacks 7 per 100: 4 wrong insert, 3 damaged label. Friday volume about double mid-week. Two packers, one label printer. About six parcels wait at the printer on a Friday. Some labels are taken early and crease.
>
> Problem: Pack Cell B ships 86% on time against 98%, and repacks 7 in every 100 parcels, worst on Friday.

**Goal / Target Condition.** A date and a number.

> Within four weeks, Pack Cell B on-time ship is at or above 98% for two consecutive weeks, and repacks are at or below 2 per 100 parcels.

**Root Cause Summary.** Paste the cause you marked in Module 09, not every factor.

> Root cause (Management / System): Friday orders are released as a peak with no cap, onto one shared printer, so parcels queue and labels are taken early and crease.
>
> Contributor (Process / Method): there is no insert check before the label prints, so wrong inserts reach the label. The cell treats a check as containment while the root cause is worked.

**Countermeasures.** Matched to those causes. Say which one is containment.

> 1. Containment: one insert check, posted, before the label prints.
> 2. Root cause: a cap on how far Friday's volume may sit above a normal day, with the overflow packed earlier in the week.

**Implementation Plan.** The same promises as the actions, so the A3 and the action list cannot drift.

> Maya: Pack Cell B late shipments: tally repacks for five shifts, due this Friday. Luis: Pack Cell B late shipments: time the Friday printer queue, due this Friday. Maya: Pack Cell B late shipments: trial an insert check before the label prints, due next Wednesday.

When the Friday cap is agreed, Luis creates a fourth action, **Pack Cell B late shipments: agree the Friday cap with planning**, and the same line is added here.

If an action title changes, change this section the same day.

[↑ Back to TOC](#table-of-contents)

---

## 4. Results and follow-up

After the benefit has an actual, edit the A3.

**Results.** The measured outcome, including a miss.

> Repacks moved from 7 to 3 per 100 in the second week. On-time ship moved from 86% to 93%. Target 98% and 2 per 100 are not met. Printer queue on Friday dropped from roughly six parcels waiting to two after the cap.

**Follow-up.** What becomes the standard, and what remains open.

> Keep the insert-check card on both stations and add it to the 5S template. Leave the item In Progress until on-time ship holds at 98% for two weeks, or open a second countermeasure for the remaining gap. Review the Friday cap at the next planning meeting.

Then Luis, or another manager, sets the A3 to **Closed** only when that follow-up is either done or explicitly handed to a new item. A closed A3 with a blank Results section is a story that stopped at the hope.

[↑ Back to TOC](#table-of-contents)

---

## 5. Coaching and print

The owner of the A3 is the person who can tell the story. Luis may own the report. Maya should be able to correct Current State, because she saw the queue. A coaching conversation is reading each section and asking "how do you know?" Current State is answered with the KPI and the tally. Root Cause Summary is answered with the why chain. Goal is answered with the target on the benefit.

On the A3 page, the detail view labels the goal **Goal / Target**. The form calls the same field **Goal / Target Condition**.

**Print / Save PDF** uses the browser print dialog. Empty sections are hidden, on screen and on paper, so a printed A3 with no Root Cause Summary simply has no such box. Check that every section you mean to show has text before you print. Print when you need the story on paper at the cell. The screen remains the copy you update.

[↑ Back to TOC](#table-of-contents)

---

## Exercises

### Exercise 10.1 — Draft the goal

Write the Goal / Target Condition in two sentences. Include both numbers from the case, a time box, and no countermeasure.

<details>
<summary>Answer</summary>

Within four weeks, Pack Cell B on-time ship is at or above 98% for two consecutive weeks, and repacks are at or below 2 per 100 parcels. The goal names the gap to close and the window. The insert check and the volume cap belong in Countermeasures.

</details>

[↑ Back to TOC](#table-of-contents)

---

### Exercise 10.2 — Implementation that matches the actions

You have three actions from Module 04: the five-shift tally (Maya), the Friday queue timing (Luis), and the insert-check trial (Maya). Write the Implementation Plan so a reader could find each action. What do you add when Luis takes on the Friday cap?

<details>
<summary>Answer</summary>

List each action with the owner and the due date, in the same words as the action titles. When the Friday cap is agreed, add a fourth line and create the matching action. The plan and the action list stay twins.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Quiz

**1.** Where do you write Results?

<details>
<summary>Answer</summary>

On the edit page, after the actual benefit or KPI entry exists.

</details>

**2.** What status means the cell has accepted the story and will work the plan?

<details>
<summary>Answer</summary>

Approved.

</details>

**3.** Luis wants the A3 for Pack Cell B late shipments. Where does he find it?

<details>
<summary>Answer</summary>

Two ways. Open the item **Pack Cell B late shipments** and read its **A3 reports** card, which lists every A3 linked to it. Or open **Analysis → A3 Reports** and search for "Pack Cell B late shipments"; the search looks at titles only, which is why the A3's title starts with the item's title. The Linked Item field is what puts the report on the item's card, so always fill it.

</details>

**4.** Maya opens the A3's edit page and cannot find Approved or Closed in the Status list. Why, and what does "accepted" need?

<details>
<summary>Answer</summary>

Only a Manager or above can set Approved or Closed, so a Contributor's list leaves them out. Accepted means both parts, done by Luis: the status Approved and the **Approve** sign-off, which records Approved by and Approved at.

</details>

[↑ Back to TOC](#table-of-contents)

---

## TPS Guide note

The in-app TPS Guide's A3 chapter, *A3 Problem Solving*, describes the app the same way this module does:

- The statuses are Draft, In Review, Approved, and Closed. Only a manager or above can set Approved or Closed.
- Closed is not blocked when Results is empty. That check is yours.
- The A3 does not link to a root-cause record directly. Both link to the same item, and the item page lists both. Copy the cause into Root Cause Summary by hand.
- An A3 links to one item at most, through Linked Item.
- PDF is the browser's print dialog, through **Print / Save PDF**.

[↑ Back to TOC](#table-of-contents)

---

## Related modules

- [Module 09 — Root cause](09-root-cause.md) is the source of Root Cause Summary.
- [Module 04 — Actions](04-actions.md) is the source of the implementation plan.
- [Module 06 — Benefits](06-benefits.md) is the source of Results.

[↑ Back to TOC](#table-of-contents)

---

**Previous:** [Module 09 — Root cause](09-root-cause.md)

**Next:** [Module 11 — Value stream](11-value-stream.md)

[Course index](../README.md)

---

&copy; 2026 UncleJS &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
