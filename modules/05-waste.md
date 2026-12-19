# Module 05 — Waste

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-05%20Waste-blue)
![Level](https://img.shields.io/badge/Level-Intermediate-yellow)
![Author](https://img.shields.io/badge/Author-UncleJS-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> Waste is anything the customer does not need you to do. The app asks you to name which kind you saw, and whether the driver is unevenness or overburden.

---

## Learning outcomes

By the end of this module you will be able to:

- Separate muda, muri, and mura
- Name the eight muda types in the app
- Log a waste observation and link it to an item
- Choose the type that matches the cause, not only the pile you can see

[↑ Back to TOC](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. Three Ms](#1-three-ms)
- [2. The eight wastes](#2-the-eight-wastes)
- [3. Overburden and unevenness](#3-overburden-and-unevenness)
- [4. Log an observation](#4-log-an-observation)
- [5. What you do with the list](#5-what-you-do-with-the-list)
  - [Reading the Waste Identification list](#reading-the-waste-identification-list)
- [Exercises](#exercises)
  - [Exercise 5.1 — Label the sighting](#exercise-51--label-the-sighting)
  - [Exercise 5.2 — Write the observation](#exercise-52--write-the-observation)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## 1. Three Ms

Muda is waste: effort that does not change the parcel into what the customer asked for. Muri is overburden: a person or a machine pushed past a steady pace. Mura is unevenness: the same cell idle on Wednesday and buried on Friday.

Muda is often the thing you see. Muri and mura are often why it came back. Pack Cell B's damaged labels are defects, which is muda. The shared printer and the Friday spike are why the labels get damaged and why shipments leave late. If you only coach "be more careful", the Friday pile returns the defect next week.

When you log a sighting, ask which M you are actually recording. The waste type list shows the three-M tag next to the label, for example `Waiting (muda)` or `Overburden (Muri) (muri)`.

[↑ Back to TOC](#table-of-contents)

---

## 2. The eight wastes

The app's muda types are:

| Type in the app | What it looks like in Pack Cell B |
|---|---|
| Defects | A parcel opened and repacked |
| Overproduction | Parcels packed on Wednesday for orders that are not due |
| Waiting | A packer standing at the shared printer or tape machine |
| Non-utilised Talent | Maya sees the insert error and has no path to change the check |
| Transport | Cartons carried to a second bench because the first is blocked |
| Inventory | A stack of pre-printed labels for products that are not in today's orders |
| Motion | Reaching across the bench for tape, then back for the scanner |
| Over-processing | A second quality check that repeats a check the printer could enforce |

A memory line some teams use is DOWNTIME: defects, overproduction, waiting, non-utilised talent, transport, inventory, motion, over-processing. The app's labels are the names you must pick. Use those words in the description too, so a search finds them. The waste type list is fixed: under **Admin → Lookups** it is read-only, so even Priya cannot add or rename a type.

[↑ Back to TOC](#table-of-contents)

---

## 3. Overburden and unevenness

| Type in the app | Pack Cell B example |
|---|---|
| Overburden (Muri) | Two packers, one printer, Friday volume double the mid-week day, overtime as the relief valve |
| Unevenness (Mura) | Monday and Friday peaks with a quiet Wednesday |

If you remove the defect (muda) and leave the Friday peak (mura), the printer queue (muri) rebuilds the defect. Log the unevenness as its own observation when you have seen the weekly pattern, and link both observations to the same item. The item is the problem. The observations are the evidence.

[↑ Back to TOC](#table-of-contents)

---

## 4. Log an observation

Open **Analysis → Waste**. The page is titled **Waste Identification**. Press **Log Waste** to open the form **Log Waste Observation**. The card is **Observation details**.

| Field | Required | What to enter |
|---|---|---|
| Waste Type | Yes | One type from the list. The three-M tag is part of the choice |
| Description | Yes, at least 5 characters | What you saw, where, and a rough size |
| Status | Yes | Draft while you are still writing. The status list is the item status list |
| Observed Date | No | When you stood at the bench. Set it. A blank "now" is easy to misread later |
| Assigned To | Yes | The person who will turn this into action. Maya for a bench sighting she will tally. Luis if the next step is a roster or a machine decision |
| Area | No | **Pack Cell B**. The list holds the areas an admin created. Leave it on **No area** only if the sighting has no single place |
| Linked Item | No | Link **Pack Cell B late shipments** once that item exists. The list shows the reference and the title, such as `#KZ-2026-0001 Pack Cell B late shipments` |

Pick the area, and still name the exact spot in the description: "Pack Cell B, shared label printer, Friday 15:40, six parcels waiting." The area groups the observation with the cell. The description says which bench and which machine.

The status dropdown is the item status list. The app will accept a jump, including from Draft straight to Closed. Use **Draft** while you are still writing, then **Submitted** once Luis has seen it. On a waste observation the status is a label.

**Log observation** saves the row. Open it later to edit, or archive it if it was a duplicate. Managers and above archive. Contributors create and update.

The description placeholder in the app asks for what, where, and estimated impact. Follow that shape:

> Friday 15:40 at the shared label printer in Pack Cell B. Six parcels waited while one printer served two packers. Two labels creased in the rush and those parcels were repacked.

[↑ Back to TOC](#table-of-contents)

---

## 5. What you do with the list

A list of observations is a catalogue, not a fix. The path is:

1. Log what you saw, with the type that matches the driver when you know it.
2. Link the observation to an item.
3. Add actions on that item.
4. Later, open **Stats** and read the **Waste Heatmap** to see which types dominate the workspace.

If the same waiting observation appears every Friday, you have a pattern. That pattern is a candidate for a kaizen event (Module 12) and for a value-stream node whose lead time is mostly queue (Module 11).

### Reading the Waste Identification list

The list has six columns: **Observation**, **Type**, **Category**, **Status**, **Area**, and **Observed**. Click a heading to sort the whole list by it.

| Column | What it shows |
|---|---|
| Category | The three-M tag of the type: MUDA, MURI, or MURA |
| Status | The observation's status, such as Draft or Submitted |
| Area | The area picked on the form, or "—" when none was |

Sort by **Area** to group Pack Cell B's sightings together. To find one machine, search the descriptions: type "printer" in **Search observations…** to find every printer sighting. That is why the exact spot still goes in the description.

[↑ Back to TOC](#table-of-contents)

---

## Exercises

### Exercise 5.1 — Label the sighting

Give the waste type, and the three M, for each note.

1. Wednesday's team packed 40 parcels that are not due until next Monday.
2. Maya walks eight steps to the tape machine on every parcel.
3. Friday overtime is how the cell finishes. Both packers skip breaks.
4. Orders arrive in a flood on Friday and a trickle on Wednesday.
5. A packer knows a faster insert sequence and has never been asked.

<details>
<summary>Answer</summary>

1. Overproduction (muda).
2. Motion (muda).
3. Overburden (muri).
4. Unevenness (mura).
5. Non-utilised Talent (muda).

</details>

[↑ Back to TOC](#table-of-contents)

---

### Exercise 5.2 — Write the observation

Draft the description you would save for the shared printer. Name the waste type, the status, the assignee, and the linked item title.

<details>
<summary>Answer</summary>

- Waste Type: Waiting, or Overburden (Muri) if you are recording the load on the printer and the people. Waiting is the queue you see. Overburden is the reason it persists on Friday. Either is acceptable if the description states both the queue and the Friday load. A strong pair is two observations.
- Status: Draft, then Submitted once Luis has seen it.
- Assigned To: Luis Ortega if the next decision is equipment or roster. Maya Chen if the next step is a tally she will do.
- Linked Item: Pack Cell B late shipments.
- Description: include Pack Cell B, Friday, the shared printer, the number waiting, and the creased labels that became repacks.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Quiz

**1.** Why is "eliminate waste" an incomplete instruction?

<details>
<summary>Answer</summary>

The waste you see is often produced by overburden or unevenness. Removing the defect and leaving the Friday peak lets the defect return.

</details>

**2.** Where do you record the bench location on a waste observation?

<details>
<summary>Answer</summary>

Pick the cell in **Area**, such as Pack Cell B, and name the exact bench or machine in the description. The list can sort by area, and search reads the description.

</details>

**3.** What is the Waste Heatmap for?

<details>
<summary>Answer</summary>

It is on Stats. It shows which waste types dominate, so the cell can see a pattern across observations.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Related modules

- [Module 03 — Improvement items](03-improvement-items.md) is the record you link.
- [Module 07 — KPIs and stats](07-kpis-and-stats.md) holds the heatmap.
- [Module 11 — Value stream](11-value-stream.md) turns waiting into a lead time on a map.

[↑ Back to TOC](#table-of-contents)

---

**Previous:** [Module 04 — Actions](04-actions.md)

**Next:** [Module 06 — Benefits](06-benefits.md)

[Course index](../README.md)

---

&copy; 2026 UncleJS &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
