# Module 09 — Root cause

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-09%20Root%20cause-blue)
![Level](https://img.shields.io/badge/Level-Advanced-orange)
![Author](https://img.shields.io/badge/Author-UncleJS-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> A root-cause record forces a problem statement, then a chain of whys or a fishbone, before the cell spends Friday on the wrong fix.

---

## Learning outcomes

By the end of this module you will be able to:

- Write a problem statement with facts and a gap
- Add up to five whys, each with a because
- Add fishbone factors and mark a root cause
- Move the record from Draft toward Closed without skipping the thinking

[↑ Back to TOC](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. Cause before countermeasure](#1-cause-before-countermeasure)
- [2. Create the record](#2-create-the-record)
- [3. Five whys](#3-five-whys)
- [4. Fishbone](#4-fishbone)
- [5. Status](#5-status)
- [Exercises](#exercises)
  - [Exercise 9.1 — Write the problem statement](#exercise-91--write-the-problem-statement)
  - [Exercise 9.2 — Five whys for the creased label](#exercise-92--five-whys-for-the-creased-label)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## 1. Cause before countermeasure

"Be more careful" is a slogan. It does not say which check failed, or why Friday makes the check fail. Root cause work is how the cell earns the right to change the process.

Open **Analysis → Root Cause**. The record must point at an item. Create **Pack Cell B late shipments** first if it does not exist. Keep one root-cause record on that item so the actions and the A3 use the same cause. The app will also save a second record on the same item.

The method list includes 5-Why, Ishikawa / Fishbone, Fault Tree Analysis, 8D, Pareto Analysis, FMEA, and Simple (direct cause). This module teaches the two the screen is built to capture in detail: five whys, and the fishbone card. Pick **5-Why** or **Ishikawa / Fishbone** as the method. You can still fill both cards. The method names the one you are treating as primary.

[↑ Back to TOC](#table-of-contents)

---

## 2. Create the record

Open **New RCA** and save with **Create RCA**. The form asks for:

| Field | Required | Pack Cell B example |
|---|---|---|
| Linked Item | Yes | `#KZ-2026-0001 Pack Cell B late shipments`. The list shows each item's reference before its title |
| Name | Yes, 3 to 160 characters | Friday printer queue and repacks |
| Problem Statement | Yes, at least 10 characters | See the pattern below |
| RCA Method | Yes | 5-Why |
| Status | Yes | Draft. It is the only choice |
| Lead Analyst | Yes | Luis Ortega, with Maya in the conversation |
| Notes | No | Who was at the bench, and which shifts you watched |

Every record starts as **Draft**. The app refuses any other status on create, so no record can skip the review in [section 5](#5-status).

The 10-character minimum on Problem Statement is checked when you create the record. Keep the statement that full when you edit it later.

On the record's page, the Lead Analyst shows as **Assigned To**. It is the same person.

The item's own page lists the record too. Its **Root cause analyses** card shows every root-cause record linked to the item, with its status. **View all** opens **Root Cause** filtered to that item. A second record on the same item shows up there at once, which makes a duplicate easy to spot.

A useful problem statement has four parts:

1. What is wrong, in the customer's or the next process's terms.
2. Where.
3. The size of the gap, with the unit.
4. Since when, if you know.

> Pack Cell B on-time ship is 86% against a target of 98%. 7 in every 100 parcels are repacked because the insert is wrong or the label is damaged. The gap shows up as a weekly pattern, worst on Friday.

Avoid causes in the statement. "Two packers share one printer" may turn out to be part of the cause, so it waits for the why chain. "Because people rush" belongs in a why, after you have watched a shift. Avoid solutions. "We need a second printer" is a countermeasure, and it waits until a why chain supports it.

[↑ Back to TOC](#table-of-contents)

---

## 3. Five whys

Open the root-cause record. The **5 Whys** card is a list of rows. Each row has **Why** and **Because**. You can save at most five. Why must be at least 3 characters. Because may be left blank. Still write a because you saw or counted. **Save whys** writes the chain.

Work from the problem statement, not from a favourite solution.

| Step | Why | Because |
|---|---|---|
| 1 | Why are parcels repacked? | The label is creased or the insert does not match the order |
| 2 | Why is the label creased? | It is grabbed from the printer while the previous job is still feeding |
| 3 | Why are two jobs fighting for one printer? | Both packers share one printer and Friday volume is about double mid-week |
| 4 | Why does Friday volume arrive as a peak? | Orders are released in a batch instead of levelled across the week |
| 5 | Why has the batch release stayed? | The cell has no agreed rule for how many parcels Friday may receive above a normal day |

Stop earlier if the next why is outside the cell's reach and you have a cause you can act on. Five is the maximum on the card, not a quota. A chain that repeats "because people don't care" is a stop sign: go back to the bench.

The because should be something you saw or counted. Module 05's waiting observation and Module 07's queue KPI are the evidence you can name in Notes.

[↑ Back to TOC](#table-of-contents)

---

## 4. Fishbone

The **Fishbone** card is for causes that sit in different categories at once. **Add factor**, then:

| Field | What you enter |
|---|---|
| Category | Process / Method, People / Training, Equipment / Machine, Material / Input, Environment, Measurement / Data, or Management / System |
| Factor | A short cause, specific to Pack Cell B, at least 3 characters |
| Root cause | Tick this on the factor you will actually counter. Leave the others as contributors |

Example factors:

| Category | Factor | Root cause? |
|---|---|---|
| Equipment / Machine | One label printer for two packers | Yes, if the chain supports it |
| Management / System | Friday volume about double mid-week with no cap | Yes, often the deeper cause |
| Process / Method | No insert check before the label prints | A contributor you can remove this week |
| People / Training | New Friday packer has not been shown the insert card | A contributor, not the weekly pattern |
| Material / Input | Label stock that creases when grabbed early | Check it. Do not assume it |
| Measurement / Data | Repacks were not counted by cause until the tally | This hid the problem. It did not crease the labels |

If you have met the 6M fishbone, the app's seven categories map onto it like this:

| 6M | App category |
|---|---|
| Man | People / Training |
| Machine | Equipment / Machine |
| Method | Process / Method |
| Material | Material / Input |
| Measurement | Measurement / Data |
| Mother Nature (environment) | Environment |
| (a seventh bone) | Management / System |

Management / System is the bone the classic 6M leaves out. It holds rules, plans, and decisions above the cell, such as how Friday orders are released.

Tick **Root cause** on the factor the actions will attack. A fishbone with every box ticked has not chosen. **Save fishbone** stores the factors. Every factor needs a category and at least 3 characters. If one does not, the card says "Each factor needs a category and at least 3 characters." and saves nothing.

**Stats → RCA Themes** is a pie of factors by category across all records that are not archived. It counts every factor, ticked as root cause or not. It covers the last 90 days by default, and the page lets you pick 30, 180, or 365 days. **Save fishbone** rewrites the whole list, so a factor counts from the last time the card was saved. If Equipment dominates every record, the workspace has a pattern Priya should see.

[↑ Back to TOC](#table-of-contents)

---

## 5. Status

To change the status, open the record, choose **Edit**, change **Status**, and **Save changes**. Use this sequence:

| Status | When |
|---|---|
| Draft | The statement or the chain is still being written |
| In Review | Luis or Priya is reading the chain against the bench facts |
| Approved | The cell accepts the cause and will write actions and the A3 from it |
| Closed | The item that used this cause has been verified, or the record is finished as a thinking document |

Read the chain out loud at the bench before **Approved**. If Maya says the fourth why is wrong, the status stays **In Review** and the why changes. An approved cause that the packer does not recognise will produce actions nobody believes.

The app enforces the order on every edit. The **Status** list on the edit form shows only the current status and the moves allowed from it. From each status you can move only to these:

| From | You can move to |
|---|---|
| Draft | In Review |
| In Review | Draft, Approved |
| Approved | In Review, Closed |
| Closed | In Review |

A step the table does not allow is not offered. Go through **In Review** first. A closed record that needs another look goes back to **In Review**, not straight to Draft.

**Approved** and **Closed** need a manager or above. A contributor's Status list leaves them out, and the app refuses the save if one is sent anyway. Maya can move the record between Draft and In Review, and back to In Review from Approved or Closed. Luis or Priya makes the approving and closing saves.

Moving to **Approved** fills **Reviewed By** with the person who saved the change, and **Reviewed At** with the time. Moving back to **Draft** or **In Review** clears both. **Closed** keeps them. Because only a manager can approve, Reviewed By always names a manager who signed the cause off.

The app checks the order, not the content. An Approved record with an empty chain is a bad record the form will still accept.

Archive, for managers and above, is for a duplicate record. Closing is for a record that did its job.

[↑ Back to TOC](#table-of-contents)

---

## Exercises

### Exercise 9.1 — Write the problem statement

Maya's five-shift tally (Module 04) splits the repacks by cause. Of the 7 repacks in every 100 parcels, 4 are a wrong insert and 3 are a damaged label. Write a problem statement for the insert errors only. Include the count, the place, and the effect on the customer. Do not mention a second printer or an insert check.

<details>
<summary>Answer</summary>

A model answer:

> In Pack Cell B, 4 in every 100 parcels are opened and repacked because the insert does not match the order. That is 4 of the 7 repacks per 100 in Maya's five-shift tally. A wrong insert that is not caught reaches the customer, and every one that is caught costs a repack.

Why it works:

- What is wrong, in the customer's terms: the insert does not match the order.
- Where: Pack Cell B.
- The size, with the unit: 4 in every 100 parcels, and its share of the 7.
- When: the tally's five shifts. Add "worst on Friday" only if the tally shows it.

It names no cause and no countermeasure. "No check before the label prints" is a why. "Add an insert check" is an action.

</details>

[↑ Back to TOC](#table-of-contents)

---

### Exercise 9.2 — Five whys for the creased label

Write three to five why/because rows starting from creased labels. Mark which factor you would tick as root cause on the fishbone, and its category.

<details>
<summary>Answer</summary>

A valid chain:

1. Why creased labels? Because labels are taken before the printer finishes feeding.
2. Why the rush? Because parcels queue at a single shared printer.
3. Why one printer under a queue? Because Friday volume is about double a mid-week day.
4. Why the double day? Because release is batched, with no cap against a normal day.

Root cause tick: Management / System — Friday volume is uncapped. Equipment / Machine remains a contributor (one printer). The insert-check gap is a separate factor under Process / Method.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Quiz

**1.** What is the maximum number of whys on the card?

<details>
<summary>Answer</summary>

Five.

</details>

**2.** Why does the problem statement avoid the countermeasure?

<details>
<summary>Answer</summary>

The statement fixes the gap you are explaining. A solution in the first sentence ends the search.

</details>

**3.** What does the Root cause checkbox mean?

<details>
<summary>Answer</summary>

This factor is the one the actions will attack. Other factors can stay on the fishbone as contributors.

</details>

**4.** Can you move a root-cause record from Draft straight to Approved?

<details>
<summary>Answer</summary>

No. Draft can only move to In Review, and the Status list offers nothing else. A manager approves from In Review, and Reviewed By records who saved it.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Related modules

- [Module 05 — Waste](05-waste.md) supplies the sightings the whys should match.
- [Module 10 — A3 reports](10-a3-reports.md) copies the accepted cause into Root Cause Summary.
- [Module 04 — Actions](04-actions.md) is where the chosen cause becomes tasks.

[↑ Back to TOC](#table-of-contents)

---

**Previous:** [Module 08 — 5S audits](08-five-s-audits.md)

**Next:** [Module 10 — A3 reports](10-a3-reports.md)

[Course index](../README.md)

---

&copy; 2026 UncleJS &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
