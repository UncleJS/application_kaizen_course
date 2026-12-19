# Module 11 — Value stream

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-11%20Value%20stream-blue)
![Level](https://img.shields.io/badge/Level-Advanced-orange)
![Author](https://img.shields.io/badge/Author-UncleJS-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> A value-stream map shows the path of the parcel, including the waiting. The app's canvas is where Pack Cell B's shared printer becomes a number instead of a complaint.

Before Area shows Pack Cell B on a map, Priya creates that area. The short setup is in [Module 02](02-navigating-the-app.md). [Module 13](13-governance-and-sustain.md) is the full lesson.

---

## Learning outcomes

By the end of this module you will be able to:

- Say what a value stream includes besides the packing steps
- Create a current-state map and a future-state map
- Place nodes, connect them, and enter cycle time, lead time, inventory, and operators
- Work out lead time, cycle time, and process efficiency by hand, in seconds
- Mark the delay with a kaizen burst and turn that burst into an item

[↑ Back to TOC](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. The stream, not the bench](#1-the-stream-not-the-bench)
- [2. Create the map](#2-create-the-map)
- [3. Draw the current state](#3-draw-the-current-state)
- [4. Read the times](#4-read-the-times)
- [5. Draw the future state](#5-draw-the-future-state)
- [6. From burst to item](#6-from-burst-to-item)
- [Exercises](#exercises)
  - [Exercise 11.1 — Choose the nodes](#exercise-111--choose-the-nodes)
  - [Exercise 11.2 — From burst to item](#exercise-112--from-burst-to-item)
  - [Exercise 11.3 — Draw the future state](#exercise-113--draw-the-future-state)
- [Quiz](#quiz)
- [TPS Guide note](#tps-guide-note)
- [Related modules](#related-modules)

---

## 1. The stream, not the bench

A value stream is every step from the customer's order to the parcel that leaves, including the queues. Packing is one box. Waiting for the printer is part of the stream even though nobody calls it a process step on the roster.

Map to see three things:

- Where time is work, and where time is waiting
- Where inventory sits (pre-packed parcels, spare labels)
- Which step is the one an item should attack

Just-in-time shows up here as the question "why is this pile here?" A pile of Wednesday parcels packed for next Monday is inventory in the stream. It feels like progress. On the map it is a triangle between two steps, with a quantity.

[↑ Back to TOC](#table-of-contents)

---

## 2. Create the map

Open **Performance → Value Stream** and choose **New Map**. Save it with **Create Map**. A name shorter than 3 characters is rejected.

| Field | Required | Example |
|---|---|---|
| Name | Yes | Pack Cell B pack flow |
| Description | No | From order release to parcel on the outbound shelf |
| Map State | Yes | Current State |
| Assigned To | Yes | Luis Ortega |
| Area | No | Pack Cell B |

**Create Map** takes you back to the map list, not to the canvas. Click the map's row to open the canvas. The **State** column shows a short badge, **Current** or **Future**, so you can tell the two maps apart.

To change the name, description, map state, owner, or area later, open the **⋯** menu on the row and choose **Edit Details**. A Manager or above also sees **Archive** on that page. Archive a duplicate or abandoned map. The canvas itself has no details form.

Keep current and future as two maps, so the "before" picture stays intact. [Section 5](#5-draw-the-future-state) shows how.

[↑ Back to TOC](#table-of-contents)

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

The palette says to drag onto the canvas and to connect nodes to create edges. A new connection is a **Push Arrow**: material moving because the upstream step pushed it. The app also defines **Pull / Kanban**, **Information Flow**, and **Manual Info Flow**. The canvas does not offer a control to switch a link to those types. Every link you draw is a Push Arrow.

To delete a link, click the red **✕** in the middle of it. To delete a node, select it and press Delete or Backspace, or use **Delete node** in the side panel. Deleting a node also deletes its links.

Click a node to edit it. Every node has the same fields: **Label**, **Cycle Time**, **Lead Time**, **Inventory**, and **Operators**. Put each number on the node it belongs to. The wait belongs to the queue in front of the printer, not to the printer:

| Field | Printer queue (Inventory / Buffer) | Print label (Process Step) |
|---|---|---|
| Label | Printer queue | Print label |
| Cycle Time | Leave blank | 20s, the time to print one label |
| Lead Time | 6m, how long a parcel waits on a Friday | Leave blank. With no wait inside the step, it equals the cycle time |
| Inventory | 6 units, the parcels waiting | Leave blank |
| Operators | Leave blank | 1 |

Operators on Print label is 1, not 2. One packer stands at the printer at a time, and each packer is already counted on their own steps. Writing 2 here counts the same people twice. The sharing shows up where it really happens: in the queue node. Use 0 instead if your cell treats printing as an unattended machine step. Either way, say which you chose in the map description.

**Save** on the toolbar writes the canvas. The toolbar shows **Unsaved changes** until you do. Viewers can look. Contributors and above can edit.

Walk the flow before you decorate it. An honest current state for this cell is short:

1. Supplier: order release
2. Inventory: Friday batch waiting
3. Process: pick
4. Process: insert
5. Inventory: printer queue
6. Process: print label
7. Process: tape and sort
8. Customer: outbound shelf

Put a kaizen burst on the printer queue.

[↑ Back to TOC](#table-of-contents)

---

## 4. Read the times

**Cycle time** is how long a step takes to finish one parcel once it starts: the printer printing, the hands inserting. It is the step's own time, whether a person or a machine does the work. It does not include waiting in front of the step.

**Lead time** is the elapsed time a parcel spends, including the waiting. For a queue, it is the wait. For the whole stream, it is the time from order release to the outbound shelf.

When lead time is many times the total cycle time, the waste is waiting, not slow hands.

Do the sum by hand, in one unit. Seconds keep it simple. Here are Luis's Friday numbers for the current-state map:

| Node | Cycle time | Wait | Seconds |
|---|---|---|---|
| Friday batch waiting (20 parcels) | | 20m | 1,200 |
| Pick | 40s | | 40 |
| Insert | 15s | | 15 |
| Printer queue (6 parcels) | | 6m | 360 |
| Print label | 20s | | 20 |
| Tape and sort | 25s | | 25 |

- Total cycle time: 40 + 15 + 20 + 25 = **100 seconds**.
- Lead time: 1,200 + 40 + 15 + 360 + 20 + 25 = **1,660 seconds**, about 28 minutes.
- Process efficiency: 100 ÷ 1,660 = **about 6%**.

A parcel is worked on for about 6% of its time in the cell. The rest is waiting. A faster printer setting would save seconds out of the 100. The queue and the batch hold more than 1,500 of the 1,660. That matches the waste observation and the fifth-why discussion: the improvement is the queue and the Friday release, not the printer speed.

Convert before you add. "20m + 6m + 100s" mixes units and invites a wrong total. The canvas does not add anything up for you. The fields are text, and the sum is yours.

If the map says something else, believe the bench and correct the map. The map is a model of what you saw. Add the numbers you counted. A lead time with no count is a guess, and it will lose the argument with a loud opinion.

[↑ Back to TOC](#table-of-contents)

---

## 5. Draw the future state

The future-state map shows the stream after the countermeasures, with the same kinds of nodes. Draw only the future you are willing to fund and staff. A map full of new machines is a wish list.

The app cannot copy a map. A future state is a new map that you draw again:

1. On the map list, choose **New Map**.
2. Name it **Pack Cell B pack flow future**. Set **Map State** to **Future State**. Use the same owner and area as the current map.
3. **Create Map**, then click its row to open the canvas.
4. Redraw the nodes from the current map, in the same order. Keep the current map open in another tab to copy the numbers from.
5. Change only the nodes the countermeasures change, and add a kaizen burst beside each change.
6. **Save**.

For Pack Cell B, the countermeasures are the Friday cap and the insert check (Module 10):

| Node | Current | Future | Why it changes |
|---|---|---|---|
| Friday batch waiting | 20 parcels, 20m | 10 parcels, 10m | The cap moves part of Friday's volume earlier in the week |
| Insert | 15s | 20s | The insert check adds 5 seconds to each parcel |
| Printer queue | 6 parcels, 6m | 2 parcels, 2m | Less volume arrives at once at the shared printer |
| Print label | 20s | 20s | No change. Same printer, same setting |

Put a burst labelled "Friday cap" beside the Friday batch, and a burst labelled "Insert check" beside the insert step.

The insert step got slower and the stream got faster. That is normal. A check costs seconds at one step. The queue it helps remove cost minutes.

The current map stays as it was. It is the "before" the future map is measured against. When the countermeasures are in place and the bench shows the new numbers, the future map has become today. Draw the next current state as a new map, so each picture keeps its date.

[↑ Back to TOC](#table-of-contents)

---

## 6. From burst to item

The kaizen burst is the bridge to the rest of the app:

1. Name the burst for the queue, such as "Friday printer queue".
2. Open **Items** and create or reuse **Pack Cell B late shipments**.
3. Put the map name and the lead-time numbers in the item description.
4. Point the A3 Current State at the same numbers.
5. Add the item's reference to the burst label, such as "Friday printer queue, KZ-2026-0001", and **Save** the map. The reference is on the item page, before the title.

The canvas does not open the item for you, and a burst cannot be linked to an item. The discipline is to leave the burst only when an item exists with an owner.

[↑ Back to TOC](#table-of-contents)

---

## Exercises

### Exercise 11.1 — Choose the nodes

List the node types, in order, for the current state from order release to the outbound shelf. Mark which node gets the kaizen burst. Then fill in the printer queue node and the Print label node, using 20 seconds of printing, about 6 minutes of Friday waiting, and 6 parcels in the queue.

<details>
<summary>Answer</summary>

Supplier (order release) → Inventory (Friday batch) → Process (pick) → Process (insert) → Inventory (printer queue) → Process (print label) → Process (tape and sort) → Customer (outbound). The burst goes on the printer queue.

- Printer queue node: Inventory 6 units, Lead Time 6m.
- Print label node: Cycle Time 20s, Operators 1. Lead Time blank, because the wait is on the queue node.

</details>

[↑ Back to TOC](#table-of-contents)

---

### Exercise 11.2 — From burst to item

The burst is labelled "Friday printer queue". Write the item description sentences that quote the map, and say which map state you drew this on.

<details>
<summary>Answer</summary>

Description includes: current-state map "Pack Cell B pack flow"; print cycle time 20s; about 6 parcels waiting at the printer on a Friday, for about 6m; stream lead time about 1,660 seconds against 100 seconds of cycle time; two packers on one printer. Map state: Current State. The item title remains Pack Cell B late shipments, assigned to Luis, type Problem / Defect.

</details>

[↑ Back to TOC](#table-of-contents)

---

### Exercise 11.3 — Draw the future state

Using the future numbers in [section 5](#5-draw-the-future-state), work out the future lead time, total cycle time, and process efficiency in seconds. Then say how you create the map in the app.

<details>
<summary>Answer</summary>

- Total cycle time: 40 + 20 + 20 + 25 = **105 seconds**. The insert check added 5.
- Lead time: 600 + 40 + 20 + 120 + 20 + 25 = **825 seconds**, about 14 minutes, down from 1,660.
- Process efficiency: 105 ÷ 825 = **about 13%**, up from about 6%.

In the app: **New Map**, name "Pack Cell B pack flow future", Map State **Future State**, same owner and area. Maps cannot be copied, so open the new map and redraw every node, changing the Friday batch, insert, and printer queue nodes. Add the two bursts and **Save**. The current map is left unchanged.

</details>

[↑ Back to TOC](#table-of-contents)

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

Cycle time is how long the step takes to finish one parcel once it starts, by person or machine. Lead time is the elapsed time, including the wait in front of the step. Put the wait on the queue node.

</details>

**3.** How do you remove a link between two nodes?

<details>
<summary>Answer</summary>

Click the red ✕ in the middle of the link, then **Save**.

</details>

**4.** How do you start a future-state map from the current one?

<details>
<summary>Answer</summary>

You cannot copy it. Create a new map with Map State **Future State** and redraw the nodes.

</details>

[↑ Back to TOC](#table-of-contents)

---

## TPS Guide note

The in-app TPS Guide's value-stream chapter, *Value Stream Mapping*, describes the editor the way this module does:

- Process nodes have no Uptime or Batch Size fields. The fields are Label, Cycle Time, Lead Time, Inventory, and Operators. Write uptime or batch size in a Data Box if you need them.
- A kaizen burst is a drawing element. It cannot be linked to an item or an event, so label it with the item reference or event title, create the item yourself, and quote the map in its description.
- Current and future state are two maps. Open them one after the other to compare.

The canvas does not save by itself. Press **Save** on the toolbar, and check that **Unsaved changes** has gone before you leave the map.

[↑ Back to TOC](#table-of-contents)

---

## Related modules

- [Module 05 — Waste](05-waste.md) names the waiting the map measures.
- [Module 03 — Improvement items](03-improvement-items.md) receives the burst.
- [Module 12 — Kaizen events](12-kaizen-events.md) is how a future-state change gets dates and a team.

[↑ Back to TOC](#table-of-contents)

---

**Previous:** [Module 10 — A3 reports](10-a3-reports.md)

**Next:** [Module 12 — Kaizen events](12-kaizen-events.md)

[Course index](../README.md)

---

&copy; 2026 UncleJS &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
