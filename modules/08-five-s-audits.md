# Module 08 — 5S audits

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-08%205S%20audits-blue)
![Level](https://img.shields.io/badge/Level-Intermediate-yellow)
![Author](https://img.shields.io/badge/Author-UncleJs-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> 5S makes the normal state obvious. The app holds that standard as a template, and holds each visit as a scored run. A weak score becomes an item.

Before Area shows Pack Cell B on a template, Priya creates that area. The short setup is in [Module 02](02-navigating-the-app.md). [Module 13](13-governance-and-sustain.md) is the full lesson.

---

## Learning outcomes

By the end of this module you will be able to:

- Explain the five pillars in the words the app uses
- Build a template with a pillar, a question, guidance, and a max score
- Run an audit, score it, and attach a photo
- Open an item when a score shows the standard has slipped

[↑ Back to index](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. What 5S is for](#1-what-5s-is-for)
- [2. The five pillars](#2-the-five-pillars)
- [3. Build a template](#3-build-a-template)
- [4. Run and score](#4-run-and-score)
- [5. From a low score to an item](#5-from-a-low-score-to-an-item)
- [Exercises](#exercises)
  - [Exercise 8.1 — Write three questions](#exercise-81--write-three-questions)
  - [Exercise 8.2 — Score and respond](#exercise-82--score-and-respond)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## 1. What 5S is for

5S is a workplace standard with five steps. The point is that anyone can see, without a meeting, whether Pack Cell B is in its normal state. A tape roll on the floor is obvious only after the cell has agreed that tape lives on the hook.

The app does not tidy the bench. It stores the questions you will ask every week, the scores, and the photos. **Stats → 5S Score Trend** shows whether the standard is holding after the first enthusiastic week.

Housekeeping that happens once before a tour is a clean bench for a day. 5S that is audited is a standard with a memory.

[↑ Back to index](#table-of-contents)

---

## 2. The five pillars

The template asks for a pillar on every question. The labels in the app are:

| Pillar | Japanese name in the app | In Pack Cell B |
|---|---|---|
| Sort (Seiri) | Seiri | Spare cartons and obsolete inserts are gone from the bench |
| Set in Order (Seiton) | Seiton | Tape, scanner, and today's inserts have a marked home |
| Shine (Seiso) | Seiso | The bench is clean enough that a leak or a scrap of label is visible |
| Standardise (Seiketsu) | Seiketsu | The homes and the checks are written the same way on both pack stations |
| Sustain (Shitsuke) | Shitsuke | The audit happens on the agreed day, and low scores become items |

Sort decides what may stay. Set in order decides where it stays. Shine is inspection while you clean: a damaged printer cable shows up when you wipe the shelf. Standardise makes the two stations match. Sustain is the audit itself, plus the habit of acting on it.

[↑ Back to index](#table-of-contents)

---

## 3. Build a template

Open **Events & Audits → 5S Audits**. The page has two tabs: **Audit Runs** and **Templates**. Create the template first. Save it with **Create Template**.

| Field | Required | Example |
|---|---|---|
| Name | Yes | Pack Cell B weekly 5S |
| Description | No | Weekly bench standard for both pack stations |
| Area | No | Pack Cell B |

Then add questions. Each question has:

| Field | Required | Example |
|---|---|---|
| 5S Pillar | Yes | Set in Order (Seiton) |
| Max Score | No | 3 |
| Question | Yes, at least 5 characters | Today's insert bin is the only insert bin on the bench |
| Guidance | No | Score 0 if yesterday's inserts are still in reach. Score 3 if the bin label matches today's pick list |

The form starts **Max Score** at 5. A blank value is stored as 5. Use a small max score and write the guidance so two auditors would give the same number. A question without guidance becomes a mood. A question shorter than 5 characters is rejected.

A starter set for this cell:

1. Sort — Only materials for today's orders are at the station. Max 3.
2. Set in Order — Tape, scanner, and label stock are in their marked homes. Max 3.
3. Shine — Label scraps are cleared at the end of each hour. Max 3.
4. Standardise — Both stations show the same insert-check card. Max 3.
5. Sustain — Last week's low score has an open or closed item. Max 3.

[↑ Back to index](#table-of-contents)

---

## 4. Run and score

On **Audit Runs**, create a run. Save it with **Start audit run**.

| Field | Required | Example |
|---|---|---|
| Template | Yes | Pack Cell B weekly 5S |
| Status | No | Scheduled, then In Progress while you score, then Complete |
| Scheduled Date | No | This Friday, before overtime starts |
| Auditor | Yes | Luis Ortega, or Maya on the weeks she audits the other station |
| Notes | No | Anything the scores do not capture |

Audit-run statuses are **Scheduled**, **In Progress**, and **Complete**. The app does not reject a jump between them. Still start at Scheduled, move to In Progress while you score, and set Complete when the scores are in.

Open the run's score page. Each question shows its max score. Enter a score from 0 up to that max, a note, and a photo if the bench needs evidence. **Save Scores** stores the scores. Mark the run complete when every question you intended to score has a number.

The photo is for the condition you found, and later for the condition after the action. Take it at the station, not from a tidy corner that was prepared for the audit. The file must be JPEG, PNG, or WebP, and no larger than 5 MB.

A run started from a template with no questions has nothing to score. Add questions to the template, then start a new run.

[↑ Back to index](#table-of-contents)

---

## 5. From a low score to an item

The score page records the gap. It does not create the item for you. When a question scores at the bottom of its scale, the auditor opens **Items** and logs what the score means.

Example: "Today's insert bin is the only insert bin on the bench" scores 0. Create an item:

| Field | Value |
|---|---|
| Title | Pack Cell B insert bins mixed |
| Type | Problem / Defect |
| Category | Quality |
| Status | Submitted |
| Assigned To | Maya Chen |
| Description | Weekly 5S question scored 0. Yesterday's inserts were in reach beside today's bin. See the audit photo. |

Then add an action: "Mark one insert bin for today's SKU and remove the other before the shift." Link is by words and by doing the work. When you write the item, name the template and the date so the history points at the run.

Track the pattern on **Stats → 5S Score Trend**. One bad Friday is a coaching moment. Four bad Fridays are a standard the cell does not believe.

[↑ Back to index](#table-of-contents)

---

## Exercises

### Exercise 8.1 — Write three questions

Write three template questions for the shared printer and the insert check. For each, give the pillar, the question, the guidance for a full score, and a max score.

<details>
<summary>Answer</summary>

Answers will vary. A solid set:

1. Set in Order. Question: The label printer has a marked home and a clear approach. Guidance: full score only if both packers can reach it without moving a carton. Max 3.
2. Standardise. Question: The insert-check card is posted and matches the current product family. Guidance: full score only if the card is the one agreed this month. Max 3.
3. Sustain. Question: Printer-queue issues from the last audit have an item. Guidance: full score if the item exists and has an owner. Max 3.

</details>

[↑ Back to index](#table-of-contents)

---

### Exercise 8.2 — Score and respond

The insert-bin question, max score 3, is scored 0. Photo shows two bins. Write the item title, type, the first action title, and the action's assignee. Say what you do with the audit run status when scoring is finished.

<details>
<summary>Answer</summary>

- Item title: Pack Cell B insert bins mixed
- Type: Problem / Defect
- Action title: Leave only today's insert bin at the station
- Assignee: Maya Chen
- Press **Save Scores**, then set the audit run to Complete.

</details>

[↑ Back to index](#table-of-contents)

---

## Quiz

**1.** Which pillar is the audit habit itself?

<details>
<summary>Answer</summary>

Sustain (Shitsuke).

</details>

**2.** What limits the number you can type for a question?

<details>
<summary>Answer</summary>

The question's max score. A score above that max is rejected.

</details>

**3.** Does a low score open an item automatically?

<details>
<summary>Answer</summary>

No. You create the item and describe the failed question, the date, and what the photo shows.

</details>

[↑ Back to index](#table-of-contents)

---

## Related modules

- [Module 03 — Improvement items](03-improvement-items.md) is where the low score goes.
- [Module 07 — KPIs and stats](07-kpis-and-stats.md) shows the 5S trend.
- [Module 13 — Governance and sustain](13-governance-and-sustain.md) treats the checklist as standard work.

[↑ Back to index](#table-of-contents)

---

**Previous:** [Module 07 — KPIs and stats](07-kpis-and-stats.md)

**Next:** [Module 09 — Root cause](09-root-cause.md)

[Course index](../README.md)

---

&copy; 2026 UncleJs &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
