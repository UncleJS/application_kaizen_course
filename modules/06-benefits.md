# Module 06 — Benefits

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-06%20Benefits-blue)
![Level](https://img.shields.io/badge/Level-Intermediate-yellow)
![Author](https://img.shields.io/badge/Author-UncleJS-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> A benefit is the number that says the change was for the better. Baseline, target, and actual belong on the item before anyone calls the work verified.

---

## Learning outcomes

By the end of this module you will be able to:

- Choose a benefit type and a unit
- Enter baseline, target, and actual on the right dates
- Know who can verify a benefit, what the badge means, and when to unverify
- Keep the item in progress until the actual exists

[↑ Back to TOC](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. Activity and improvement](#1-activity-and-improvement)
- [2. The benefit form](#2-the-benefit-form)
- [3. Baseline, target, and actual](#3-baseline-target-and-actual)
- [4. Verify](#4-verify)
  - [Unverify](#unverify)
- [5. One item can carry more than one benefit](#5-one-item-can-carry-more-than-one-benefit)
- [Exercises](#exercises)
  - [Exercise 6.1 — Write the repack benefit](#exercise-61--write-the-repack-benefit)
  - [Exercise 6.2 — Actual before verified](#exercise-62--actual-before-verified)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## 1. Activity and improvement

The cell can complete every action and still ship late. Actions prove that people did tasks. A benefit proves that a result moved.

Open **Work Items → Benefits**. Every benefit belongs to one item. The item page also lists the benefits hanging on it, in its **Benefits** card. **Stats → Benefit Realisation** is a table with one row per benefit type and unit across the workspace. It counts how many benefits have an actual and how many are verified. It is a summary, not a check of each benefit. [Module 07](07-kpis-and-stats.md#reading-benefit-realisation) explains how to read it.

[↑ Back to TOC](#table-of-contents)

---

## 2. The benefit form

There are two ways in:

- From the item: open **Pack Cell B late shipments** and press **Add benefit** in its **Benefits** card. The form opens with the item already chosen. This is the shortcut to use.
- From **Work Items → Benefits**, where you pick the item from a list of titles.

The form is titled **New Benefit**. Save with **Create benefit**.

| Field | Required | Purpose |
|---|---|---|
| Item | Yes | The parent, for example Pack Cell B late shipments |
| Benefit type | Yes | The kind of result |
| Assigned to | Yes | The person who should check the number. **Verified by** is the manager who later presses **Verify** |
| Unit | No | The scale, such as `% on time` or `repacks / 100` |
| Baseline | No | The number before the change. A number only, such as `86` |
| Baseline measured on | No | The day the baseline was counted |
| Target | No | The number you are aiming at. A number only |
| Actual | No | The number after the change has had time to show. A number only |
| Actual measured on | No | The day the actual was counted |
| Description | No | What was counted, what was left out, and when the baseline was taken |

Three rules save you trouble later:

- **Item and Benefit type are locked after you press Create benefit.** The edit form shows the item as plain text and has no type field. If you chose the wrong one, a manager archives the benefit and you create a new one. **Archive** asks **Archive this benefit?** before it acts.
- **Baseline, Target, and Actual take numbers only,** such as `86` or `2.5`. Put the unit in **Unit**. Text such as `86%` or `about 3` is refused with a message that the field must be a number.
- **Each measurement has its own date.** Set **Baseline measured on** when you enter the baseline, and **Actual measured on** when you enter the actual. Entering the actual later does not touch the baseline's date.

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

The built-in list has no Delivery type. On-time ship is **Other**, with the unit `% on time`. An admin can add a benefit type under **Admin → Lookups → Benefit types** if the cell wants the word Delivery on the form. Waste types are different: that list is fixed and read-only. Repacks stay **Quality Improvement**, with unit `repacks / 100`.

[↑ Back to TOC](#table-of-contents)

---

## 3. Baseline, target, and actual

Enter the baseline when you create the benefit, while the memory is fresh.

| | Pack Cell B on-time | Pack Cell B repacks |
|---|---|---|
| Baseline | 86 | 7 |
| Unit | % on time | repacks / 100 |
| Target | 98 | 2 |
| Actual | Leave blank until a full week after the change | Leave blank until the same week |

Do not type the target into Actual. Actual is a measurement, dated with **Actual measured on**. Set **Baseline measured on** when you create the benefit, for Pack Cell B the last day of the month the 86% came from. When the actual exists, edit the benefit, enter the actual, and set **Actual measured on** to the day you counted it. The benefit page shows both dates, so a reader can see how far apart the two counts were.

A benefit with a target and no actual is a promise. A workspace full of targets and empty actuals is a workspace that has not reached Check. To find the promises, open **Work Items → Benefits** and look for rows with a blank **Actual** column. The list also shows **Status**, so you can see which benefits are still **Open**.

[↑ Back to TOC](#table-of-contents)

---

## 4. Verify

Open the benefit. The badge reads **Open** until someone verifies it, then **Verified**. The page shows **Verified by** and **Verified at**.

**Verify is a manager's sign-off.** Only a Manager or Admin sees the **Verify** button. Maya, as a Contributor, can create the benefit and type the actual, but she never sees **Verify** or **Unverify**. Pressing it records the manager as **Verified by**, whether or not they are the person in **Assigned to**, and stamps **Verified at**.

Luis presses **Verify** when:

- Actual is filled in
- The unit matches how the cell counted
- He is willing to say the number is the cell's number

Verify is not the same button as the item status **Verified**. Do both, in this order:

1. Maya enters the actual on the benefit.
2. Luis verifies the benefit.
3. Luis moves the item from **In Progress** to **Verified**.
4. Luis moves the item to **Closed** when the new way is now standard work for the cell.

### Unverify

Once a benefit is verified, a manager sees **Unverify** in place of **Verify**. Pressing it clears **Verified by** and **Verified at**, and the badge goes back to **Open**.

Use it when the verified number turns out to be wrong. For example, Maya finds that her tally missed Friday's late shift. Editing the actual does not clear the verification on its own, so the badge would still say **Verified** over a number nobody checked. The clean order is: Luis presses **Unverify**, Maya corrects the actual, and Luis presses **Verify** again.

If the actual missed the target and the cell will try another countermeasure, leave the item **In Progress**, keep the actual as history in the description, and update the target only when the aim itself has changed. You can also add a second benefit for the next attempt so the first actual remains visible.

[↑ Back to TOC](#table-of-contents)

---

## 5. One item can carry more than one benefit

Late shipments and repacks may share a cause and still be two numbers. Put both benefits on **Pack Cell B late shipments** if one countermeasure is meant to move both. Give each its own type, unit, baseline, and target.

Time saving is a third benefit only if you measured hours. "Friday feels calmer" is a note. Overtime hours before and after is a **Time Saving** benefit.

[↑ Back to TOC](#table-of-contents)

---

## Exercises

### Exercise 6.1 — Write the repack benefit

Fill the form for the repack rate on item **Pack Cell B late shipments**. Assign the check to Luis. Leave actual empty. State the type, unit, baseline and its date, target, and one sentence of description.

<details>
<summary>Answer</summary>

- Item: Pack Cell B late shipments
- Benefit type: Quality Improvement
- Assigned to: Luis Ortega
- Unit: repacks / 100
- Baseline: 7
- Baseline measured on: the last day of the month the 7 was counted
- Target: 2
- Actual: blank, and Actual measured on blank
- Description: Count of parcels opened and repacked for a wrong insert or a damaged label, per 100 parcels packed. Baseline is last month.

</details>

[↑ Back to TOC](#table-of-contents)

---

### Exercise 6.2 — Actual before verified

Two weeks later Maya's tally says 3 repacks per 100. The target was 2. What do you type in Actual? Do you press Verify? What item status do you set?

<details>
<summary>Answer</summary>

Actual: 3, typed as the number only. Actual measured on: the day the tally closed. The baseline's date stays as it was. Maya enters the actual. Maya cannot press Verify. Luis presses **Verify** if he accepts 3 as the true count. The result improved from 7 and has not reached 2, so keep the item **In Progress** and add actions for the remaining gap. Move the item to **Verified** only when the cell accepts this result as the check of this countermeasure. If they accept 3 as "good enough" and adopt the new check, set the item to Verified and say in the description that the target of 2 was not met and the adopted standard is the insert check anyway. Do not invent an actual of 2.

</details>

[↑ Back to TOC](#table-of-contents)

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

**3.** Priya wants to know which benefits still have no actual. Is **Stats → Benefit Realisation** the right place to look?

<details>
<summary>Answer</summary>

Only for a count. Benefit Realisation has one row per benefit type and unit, for benefits created in the chosen window. Its **Benefits** and **With actual** columns tell her how many in that row still lack an actual, but not which ones. To find them, open **Work Items → Benefits** and look for a blank **Actual** column and an **Open** status.

</details>

**4.** Maya has typed the actual. Who presses **Verify**?

<details>
<summary>Answer</summary>

A Manager or Admin, here Luis. Contributors do not see the Verify or Unverify buttons.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Related modules

- [Module 03 — Improvement items](03-improvement-items.md) owns the status that should follow a verified benefit.
- [Module 07 — KPIs and stats](07-kpis-and-stats.md) tracks the same numbers over time.
- [Module 14 — Capstone](14-capstone.md) closes the loop only after this check.

[↑ Back to TOC](#table-of-contents)

---

**Previous:** [Module 05 — Waste](05-waste.md)

**Next:** [Module 07 — KPIs and stats](07-kpis-and-stats.md)

[Course index](../README.md)

---

&copy; 2026 UncleJS &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
