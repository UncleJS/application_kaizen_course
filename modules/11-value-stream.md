# Module 11 — Value stream

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-11%20Value%20stream-blue)
![Level](https://img.shields.io/badge/Level-Advanced-orange)
![Author](https://img.shields.io/badge/Author-UncleJs-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> A value-stream map shows the path of the parcel, including the waiting. The app's canvas is where Pack Cell B's shared printer becomes a number instead of a complaint.

Before Area shows Pack Cell B on a map, Priya creates that area. The short setup is in [Module 02](02-navigating-the-app.md). [Module 13](13-governance-and-sustain.md) is the full lesson.

---

## Learning outcomes

By the end of this module you will be able to:

- Say what a value stream includes besides the packing steps
- Create a current-state map and a future-state map
- Place nodes, connect them, and enter cycle time, lead time, inventory, and operators
- Mark the delay with a kaizen burst and turn that burst into an item

[↑ Back to index](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. The stream, not the bench](#1-the-stream-not-the-bench)
- [2. Create the map](#2-create-the-map)
- [3. Draw the current state](#3-draw-the-current-state)
- [4. Read the times](#4-read-the-times)
- [5. Future state and the burst](#5-future-state-and-the-burst)
- [Exercises](#exercises)
  - [Exercise 11.1 — Choose the nodes](#exercise-111--choose-the-nodes)
  - [Exercise 11.2 — From burst to item](#exercise-112--from-burst-to-item)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## 1. The stream, not the bench

A value stream is every step from the customer's order to the parcel that leaves, including the queues. Packing is one box. Waiting for the printer is part of the stream even though nobody calls it a process step on the roster.

Map to see three things:

- Where time is work, and where time is waiting
- Where inventory sits (pre-packed parcels, spare labels)
- Which step is the one an item should attack

Just-in-time shows up here as the question "why is this pile here?" A pile of Wednesday parcels packed for next Monday is inventory in the stream. It feels like progress. On the map it is a triangle between two steps, with a quantity.

[↑ Back to index](#table-of-contents)

---

## 2. Create the map

Open **Performance → Value Stream** and create a map. Save it with **Create Map**. A name shorter than 3 characters is rejected.

| Field | Required | Example |
|---|---|---|
| Name | Yes | Pack Cell B pack flow |
| Description | No | From order release to parcel on the outbound shelf |
| Map State | Yes | Current State |
| Assigned To | Yes | Luis Ortega |
| Area | No | Pack Cell B |

Create a second map later with the same name plus "future", and set **Map State** to **Future State**. Keep current and future as two maps so the "before" picture stays intact.

[↑ Back to index](#table-of-contents)

---

## 3. Draw the current state

Open the map. The canvas has a palette, the drawing surface, and a panel when a node is selected.

Drag a shape from the palette onto the canvas. The shapes are:

| Shape | Use it for |
|---|---|
| Process Step | Pick, insert, print label, tape, place on outbound shelf |
| Inventory / Buffer | The Friday queue, pre-packed parcels, spare label stock |
| Supplier | Whoever releases orders to the cell |
| Customer | Outbound, or the customer promise of on-time ship |
| Kaizen Burst | The problem you will turn into an item |
| Data Box | A note of the numbers for a step |
| Timeline | A strip for process time versus waiting time |

The palette says to drag onto the canvas and to connect nodes to create edges. A new connection is a **Push Arrow**: material moving because the upstream step pushed it. The app also defines **Pull / Kanban**, **Information Flow**, and **Manual Info Flow**. The canvas does not offer a control to switch a link to those types. Every link you draw is a Push Arrow. Select a link and press Delete or Backspace to remove it. Select a node and use **Delete node** in the side panel.

Click a node to edit:

| Field | What to enter for the printer |
|---|---|
| Label | Print label |
| Cycle Time | The time the printer actually runs for one parcel, such as 20s |
| Lead Time | The time from joining the queue to a finished label on a Friday, such as 6m |
| Inventory | Parcels waiting, such as 6 units |
| Operators | 2, because both packers depend on this one step |

**Save** on the toolbar writes the canvas. The toolbar shows **Unsaved changes** until you do. Viewers can look. Contributors and above can edit.

Walk the flow before you decorate it. A honest current state for this cell is short:

1. Supplier: order release
2. Inventory: Friday batch waiting
3. Process: pick
4. Process: insert
5. Inventory: printer queue
6. Process: print label
7. Process: tape and sort
8. Customer: outbound shelf

Put a kaizen burst on the printer queue.

[↑ Back to index](#table-of-contents)

---

## 4. Read the times

Cycle time is touch time: the printer running, the hands inserting. Lead time is the elapsed time, including the wait. When lead time is many times the cycle time, the waste is waiting, not slow hands.

For Pack Cell B, a 20-second print with a 6-minute Friday lead time means the improvement is the queue, not a faster printer setting. That matches the waste observation and the fifth-why discussion. If the map says something else, believe the bench and correct the map. The map is a model of what you saw.

Add the numbers you counted. A lead time with no count is a guess, and it will lose the argument with a loud opinion.

[↑ Back to index](#table-of-contents)

---

## 5. Future state and the burst

The future-state map shows the stream after the countermeasures, with the same kinds of nodes. If the Friday cap works, the inventory node in front of the printer shrinks. If each station had its own printer, the shared queue node would leave the map. Draw only the future you are willing to fund and staff. A map full of new machines is a wish list.

The kaizen burst is the bridge to the rest of the app:

1. Name the burst for the queue, such as "Friday printer queue".
2. Open **Items** and create or reuse **Pack Cell B late shipments**.
3. Put the map name and the lead-time numbers in the item description.
4. Point the A3 Current State at the same numbers.

The canvas does not open the item for you. The discipline is to leave the burst only when an item exists with an owner.

[↑ Back to index](#table-of-contents)

---

## Exercises

### Exercise 11.1 — Choose the nodes

List the node types, in order, for the current state from order release to the outbound shelf. Mark which node gets the kaizen burst. Give cycle time and lead time for the print step using 20 seconds of printing and about 6 minutes of Friday elapsed time.

<details>
<summary>Answer</summary>

Supplier (order release) → Inventory (Friday batch) → Process (pick) → Process (insert) → Inventory (printer queue) → Process (print label) → Process (tape and sort) → Customer (outbound). Burst on the printer queue, or on the print step if that is where you hang the numbers. Print node: cycle time 20s, lead time 6m, inventory 6 units on a typical Friday, operators 2.

</details>

[↑ Back to index](#table-of-contents)

---

### Exercise 11.2 — From burst to item

The burst is labelled "Friday printer queue". Write the item description sentences that quote the map, and say which map state you drew this on.

<details>
<summary>Answer</summary>

Description includes: current-state map "Pack Cell B pack flow"; print cycle time 20s; Friday lead time about 6m; about 6 parcels waiting; two packers on one printer. Map state: Current State. The item title remains Pack Cell B late shipments, assigned to Luis, type Problem / Defect.

</details>

[↑ Back to index](#table-of-contents)

---

## Quiz

**1.** Which map state do you set for the picture of today?

<details>
<summary>Answer</summary>

Current State.

</details>

**2.** What is the difference between cycle time and lead time on a node?

<details>
<summary>Answer</summary>

Cycle time is the working time of the step. Lead time is the elapsed time, including waiting.

</details>

**3.** How do you remove a link between two nodes?

<details>
<summary>Answer</summary>

Select the link and press Delete or Backspace.

</details>

[↑ Back to index](#table-of-contents)

---

## Related modules

- [Module 05 — Waste](05-waste.md) names the waiting the map measures.
- [Module 03 — Improvement items](03-improvement-items.md) receives the burst.
- [Module 12 — Kaizen events](12-kaizen-events.md) is how a future-state change gets dates and a team.

[↑ Back to index](#table-of-contents)

---

**Previous:** [Module 10 — A3 reports](10-a3-reports.md)

**Next:** [Module 12 — Kaizen events](12-kaizen-events.md)

[Course index](../README.md)

---

&copy; 2026 UncleJs &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
