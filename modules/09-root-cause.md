# Module 09 — Root cause

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-09%20Root%20cause-blue)
![Level](https://img.shields.io/badge/Level-Advanced-orange)
![Author](https://img.shields.io/badge/Author-UncleJs-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> A root-cause record forces a problem statement, then a chain of whys or a fishbone, before the cell spends Friday on the wrong fix.

---

## Learning outcomes

By the end of this module you will be able to:

- Write a problem statement with facts and a gap
- Add up to five whys, each with a because
- Add fishbone factors and mark a root cause
- Move the record from Draft toward Closed without skipping the thinking

[↑ Back to index](#table-of-contents)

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

[↑ Back to index](#table-of-contents)

---

## 2. Create the record

Open **New RCA** and save with **Create RCA**. The form asks for:

| Field | Required | Pack Cell B example |
|---|---|---|
| Linked Item | Yes | Pack Cell B late shipments |
| Name | Yes, 3 to 160 characters | Friday printer queue and repacks |
| Problem Statement | Yes, at least 10 characters | See the pattern below |
| RCA Method | Yes | 5-Why |
| Status | Yes | Draft |
| Lead Analyst | Yes | Luis Ortega, with Maya in the conversation |
| Notes | No | Who was at the bench, and which shifts you watched |

A useful problem statement has four parts:

1. What is wrong, in the customer's or the next process's terms.
2. Where.
3. The size of the gap, with the unit.
4. Since when, if you know.

> Pack Cell B on-time ship is 86% against a target of 98%. 7 in every 100 parcels are repacked because the insert is wrong or the label is damaged. The gap showed up as a weekly pattern, worst on Friday, when two packers share one label printer.

Avoid causes in the statement. "Because people rush" belongs in a why, after you have watched a shift. Avoid solutions. "We need a second printer" is a countermeasure, and it waits until a why chain supports it.

[↑ Back to index](#table-of-contents)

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

[↑ Back to index](#table-of-contents)

---

## 4. Fishbone

The **Fishbone** card is for causes that sit in different categories at once. **Add factor**, then:

| Field | What you enter |
|---|---|
| Category | Process / Method, People / Training, Equipment / Machine, Material / Input, Environment, Measurement / Data, or Management / System |
| Factor | A short cause, specific to Pack Cell B |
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

Tick **Root cause** on the factor the actions will attack. A fishbone with every box ticked has not chosen. **Save fishbone** stores the factors.

**Stats → RCA Themes** summarises categories across records. If Equipment dominates every record, the workspace has a pattern Priya should see.

[↑ Back to index](#table-of-contents)

---

## 5. Status

Use this sequence:

| Status | When |
|---|---|
| Draft | The statement or the chain is still being written |
| In Review | Luis or Priya is reading the chain against the bench facts |
| Approved | The cell accepts the cause and will write actions and the A3 from it |
| Closed | The item that used this cause has been verified, or the record is finished as a thinking document |

Read the chain out loud at the bench before **Approved**. If Maya says the fourth why is wrong, the status stays **In Review** and the why changes. An approved cause that the packer does not recognise will produce actions nobody believes.

Items and actions reject a status that skips a step. A root-cause record does not. The app will save any of these four statuses from any of the others. The sequence above is the practice. An Approved record with an empty chain is a bad record the form will still accept.

Archive, for managers and above, is for a duplicate record. Closing is for a record that did its job.

[↑ Back to index](#table-of-contents)

---

## Exercises

### Exercise 9.1 — Write the problem statement

Write a problem statement for the insert errors only. Do not mention a second printer. Include the 7-in-100 figure and the place.

<details>
<summary>Answer</summary>

Pack Cell B repacks 7 in every 100 parcels. Part of that count is a wrong insert. The statement stops at the gap and the place. A second printer is a countermeasure and stays out. Mention Friday only as a when, if you have seen the pattern, not as a solution.

</details>

[↑ Back to index](#table-of-contents)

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

[↑ Back to index](#table-of-contents)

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

[↑ Back to index](#table-of-contents)

---

## Related modules

- [Module 05 — Waste](05-waste.md) supplies the sightings the whys should match.
- [Module 10 — A3 reports](10-a3-reports.md) copies the accepted cause into Root Cause Summary.
- [Module 04 — Actions](04-actions.md) is where the chosen cause becomes tasks.

[↑ Back to index](#table-of-contents)

---

**Previous:** [Module 08 — 5S audits](08-five-s-audits.md)

**Next:** [Module 10 — A3 reports](10-a3-reports.md)

[Course index](../README.md)

---

&copy; 2026 UncleJs &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
