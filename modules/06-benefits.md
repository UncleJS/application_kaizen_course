# Module 06 — Benefits

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-06%20Benefits-blue)
![Level](https://img.shields.io/badge/Level-Intermediate-yellow)
![Author](https://img.shields.io/badge/Author-UncleJs-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> A benefit is the number that says the change was for the better. Baseline, target, and actual belong on the item before anyone calls the work verified.

---

## Learning outcomes

By the end of this module you will be able to:

- Choose a benefit type and a unit
- Enter baseline, target, and actual on the right dates
- Verify a benefit, and know what that badge means
- Keep the item in progress until the actual exists

[↑ Back to index](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. Activity and improvement](#1-activity-and-improvement)
- [2. The benefit form](#2-the-benefit-form)
- [3. Baseline, target, and actual](#3-baseline-target-and-actual)
- [4. Verify](#4-verify)
- [5. One item can carry more than one benefit](#5-one-item-can-carry-more-than-one-benefit)
- [Exercises](#exercises)
  - [Exercise 6.1 — Write the repack benefit](#exercise-61--write-the-repack-benefit)
  - [Exercise 6.2 — Actual before verified](#exercise-62--actual-before-verified)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## 1. Activity and improvement

The cell can complete every action and still ship late. Actions prove that people did tasks. A benefit proves that a result moved.

Open **Work Items → Benefits**. Every benefit belongs to one item. The item page also lists the benefits hanging on it. **Stats → Benefit Realisation** compares target and actual across the workspace, which is how Priya sees whether the programme's estimates were honest.

[↑ Back to index](#table-of-contents)

---

## 2. The benefit form

Create a benefit from **Benefits**, or from the item once you know its reference. Save with **Create benefit**.

| Field | Required | Purpose |
|---|---|---|
| Item | Yes | The parent, for example Pack Cell B late shipments |
| Benefit type | Yes | The kind of result |
| Assigned to | Yes | The person who should check the number. **Verified by** is whoever later presses **Verify** |
| Unit | No | The scale, such as `% on time` or `repacks / 100` |
| Measurement date | No | When this baseline, target, or actual was taken |
| Baseline | No | The number before the change |
| Target | No | The number you are aiming at |
| Actual | No | The number after the change has had time to show |
| Description | No | What was counted, and what was left out |

Built-in benefit types:

| Type | Example unit |
|---|---|
| Cost Saving | currency per month |
| Time Saving | hrs/week, mins/cycle |
| Quality Improvement | defects/1000, % reject |
| Safety Improvement | incidents/year |
| Capacity Increase | units/hr |
| Waste Reduction | kg/month, % scrap |
| Compliance / Risk | audit score, findings |
| People / Morale | survey score |
| Other | whatever you name in the unit |

The built-in list has no Delivery type. On-time ship is **Other**, with the unit `% on time`. An admin can add a benefit type under **Lookups** if the cell wants the word Delivery on the form. Repacks stay **Quality Improvement**, with unit `repacks / 100`.

[↑ Back to index](#table-of-contents)

---

## 3. Baseline, target, and actual

Enter the baseline when you create the benefit, while the memory is fresh.

| | Pack Cell B on-time | Pack Cell B repacks |
|---|---|---|
| Baseline | 86 | 7 |
| Unit | % on time | repacks / 100 |
| Target | 98 | 2 |
| Actual | Leave blank until a full week after the change | Leave blank until the same week |

Do not type the target into Actual. Actual is a measurement, dated with **Measurement date**. If you learn the baseline and the actual on different days, edit the benefit when the new number exists and set the measurement date to the day you counted.

A benefit with a target and no actual is a promise. **Benefit Realisation** on Stats is there to show promises beside results. A workspace full of targets and empty actuals is a workspace that has not reached Check.

[↑ Back to index](#table-of-contents)

---

## 4. Verify

Open the benefit. The badge reads **Open** until someone verifies it, then **Verified**. The page shows **Verified by** and **Verified at**.

A contributor or above who can edit the benefit sees **Verify** while it is still open. Pressing it records you as **Verified by**, whether or not you are the person in **Assigned to**. Press it when:

- Actual is filled in
- The unit matches how the cell counted
- You are willing to say the number is the cell's number

Verify is not the same button as the item status **Verified**. Do both, in this order:

1. Enter actual on the benefit.
2. Verify the benefit.
3. Move the item from **In Progress** to **Verified**.
4. Move the item to **Closed** when the new way is now standard work for the cell.

If the actual missed the target and the cell will try another countermeasure, leave the item **In Progress**, keep the actual as history in the description, and update the target only when the aim itself has changed. You can also add a second benefit for the next attempt so the first actual remains visible.

[↑ Back to index](#table-of-contents)

---

## 5. One item can carry more than one benefit

Late shipments and repacks may share a cause and still be two numbers. Put both benefits on **Pack Cell B late shipments** if one countermeasure is meant to move both. Give each its own type, unit, baseline, and target.

Time saving is a third benefit only if you measured hours. "Friday feels calmer" is a note. Overtime hours before and after is a **Time Saving** benefit.

[↑ Back to index](#table-of-contents)

---

## Exercises

### Exercise 6.1 — Write the repack benefit

Fill the form for the repack rate on item **Pack Cell B late shipments**. Assign the check to Luis. Leave actual empty. State the type, unit, baseline, target, and one sentence of description.

<details>
<summary>Answer</summary>

- Item: Pack Cell B late shipments
- Benefit type: Quality Improvement
- Assigned to: Luis Ortega
- Unit: repacks / 100
- Baseline: 7
- Target: 2
- Actual: blank
- Description: Count of parcels opened and repacked for a wrong insert or a damaged label, per 100 parcels packed. Baseline is last month.

</details>

[↑ Back to index](#table-of-contents)

---

### Exercise 6.2 — Actual before verified

Two weeks later Maya's tally says 3 repacks per 100. The target was 2. What do you type in Actual? Do you press Verify? What item status do you set?

<details>
<summary>Answer</summary>

Actual: 3. Measurement date: the day the tally closed. Press Verify if Luis accepts 3 as the true count. The result improved from 7 and has not reached 2, so keep the item **In Progress** and add actions for the remaining gap. Move the item to **Verified** only when the cell accepts this result as the check of this countermeasure. If they accept 3 as "good enough" and adopt the new check, set the item to Verified and say in the description that the target of 2 was not met and the adopted standard is the insert check anyway. Do not invent an actual of 2.

</details>

[↑ Back to index](#table-of-contents)

---

## Quiz

**1.** Which field is the number before the change?

<details>
<summary>Answer</summary>

Baseline.

</details>

**2.** What does the benefit badge say before someone presses Verify?

<details>
<summary>Answer</summary>

Open.

</details>

**3.** Why can Benefit Realisation look healthy on targets and still mean the programme has not checked?

<details>
<summary>Answer</summary>

The chart compares target and actual. Targets without actuals are plans. Realisation is the actual column.

</details>

[↑ Back to index](#table-of-contents)

---

## Related modules

- [Module 03 — Improvement items](03-improvement-items.md) owns the status that should follow a verified benefit.
- [Module 07 — KPIs and stats](07-kpis-and-stats.md) tracks the same numbers over time.
- [Module 14 — Capstone](14-capstone.md) closes the loop only after this check.

[↑ Back to index](#table-of-contents)

---

**Previous:** [Module 05 — Waste](05-waste.md)

**Next:** [Module 07 — KPIs and stats](07-kpis-and-stats.md)

[Course index](../README.md)

---

&copy; 2026 UncleJs &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
