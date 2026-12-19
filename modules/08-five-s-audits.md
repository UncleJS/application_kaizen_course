# Module 08 — 5S audits

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-08%205S%20audits-blue)
![Level](https://img.shields.io/badge/Level-Intermediate-yellow)
![Author](https://img.shields.io/badge/Author-UncleJS-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> 5S makes the normal state obvious. The app holds that standard as a template, and holds each visit as a scored run. A weak score becomes an item.

Before Area shows Pack Cell B on a template, Priya creates that area. The short setup is in [Module 02](02-navigating-the-app.md). [Module 13](13-governance-and-sustain.md) is the full lesson.

---

## Learning outcomes

By the end of this module you will be able to:

- Explain the five pillars in the words the app uses
- Build a template with a pillar, a question, guidance, and a max score, and edit it later
- Run an audit, score it, and attach a photo
- Save a draft without locking the run, and complete it, with a confirm, only when every question has a score
- Open an item when a score shows the standard has slipped

[↑ Back to TOC](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. What 5S is for](#1-what-5s-is-for)
- [2. The five pillars](#2-the-five-pillars)
- [3. Build a template](#3-build-a-template)
  - [Edit a template](#edit-a-template)
- [4. Run and score](#4-run-and-score)
  - [Save a draft or complete the run](#save-a-draft-or-complete-the-run)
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

[↑ Back to TOC](#table-of-contents)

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

> **From the TPS Guide.** Two ideas from chapter 2, *The Two Pillars: Just-In-Time and Jidoka*, sit behind the Pack Cell B questions.
>
> - **Pull** means work and material move only when the next step asks for them. "Only today's inserts at the station" is pull at the bench: inserts arrive for the orders in hand, not in a stack for next week.
> - **Poka-yoke** is mistake-proofing. A 5S question checks that people kept the standard. A poka-yoke, such as a bin slot that fits only today's insert, makes the wrong state hard to reach. When a question scores low every week, ask whether a poka-yoke could replace the reminder.

[↑ Back to TOC](#table-of-contents)

---

## 3. Build a template

Open **Events & Audits → 5S Audits**. The page has two tabs: **Audit Runs** and **Templates**. Create the template first. On **Templates**, press **New Template**.

The template is one form, **New Audit Template**. You enter the details and all the questions on the same page, then save once.

| Field | Required | Example |
|---|---|---|
| Name | Yes, at least 3 characters | Pack Cell B weekly 5S |
| Description | No | Weekly bench standard for both pack stations |
| Area | No | Pack Cell B |

Then build the questions under **Checklist Items**. Press **Add Item** once for each question. Each row has:

| Field | Required | Example |
|---|---|---|
| 5S Pillar | Yes | Set in Order (Seiton) |
| Max Score | No, 1 to 10 | 3 |
| Question | Yes, at least 5 characters | Today's insert bin is the only insert bin on the bench |
| Guidance | No | Score 0 if yesterday's inserts are still in reach. Score 3 if the bin label matches today's pick list |

When every row is filled, press **Create Template**.

Check each row before you press it. **On a new template, a row with no pillar or no question is dropped without a warning.** The template saves with fewer questions than you typed. Open the template afterwards and count the **Checklist Items**. A question shorter than 5 characters, or a name shorter than 3, makes the whole save fail with an error.

The form starts **Max Score** at 5 and accepts 1 to 10. A blank value is stored as 5. Use a small max score and write the guidance so two auditors would give the same number. A question without guidance becomes a mood.

A starter set for this cell:

1. Sort — Only materials for today's orders are at the station. Max 3.
2. Set in Order — Tape, scanner, and label stock are in their marked homes. Max 3.
3. Shine — Label scraps are cleared at the end of each hour. Max 3.
4. Standardise — Both stations show the same insert-check card. Max 3.
5. Sustain — Last week's low score has an open or closed item. Max 3.

### Edit a template

Open the template from the **Templates** tab and press **Edit**. The **Edit Audit Template** form shows the same fields and every current question. Change what you need and press **Save Changes**.

- **Add Item** adds a new question.
- **Remove** on a row takes that question out. The app does not delete it. It marks it inactive, so new runs no longer ask it. A run that already has the question keeps its text and its score, and the run page marks it **(removed from template)**. Still, change questions between runs, not while a run is still open, so one run is scored against one standard.
- The edit form checks every row. If one has no pillar or no question, it stops and asks you to fill it or remove it.

Edit the template when the cell changes the standard, for example after the insert-check card is adopted on both stations. Do not edit it in the middle of a run to make a bad score disappear.

[↑ Back to TOC](#table-of-contents)

---

## 4. Run and score

On **Audit Runs**, press **New Audit Run**. Save it with **Start audit run**.

| Field | Required | Example |
|---|---|---|
| Template | Yes | Pack Cell B weekly 5S |
| Status | No | Scheduled. If you leave it blank, the run starts as Scheduled |
| Scheduled Date | No | This Friday, before overtime starts |
| Auditor | Yes | Luis Ortega, or Maya on the weeks she audits the other station |
| Notes | No | Anything the scores do not capture |

Audit-run statuses go one way: **Scheduled → In Progress → Complete**. The app enforces it:

- A new run cannot start as **Complete**. Pick Scheduled or In Progress.
- **Complete** needs a score on every question. The app refuses it while any question is blank.
- **Complete is final.** A completed run cannot be re-scored, edited, or moved back. The **Score Run** and **Edit** buttons still show, but the save is refused.

To move a run to **In Progress** when you start scoring, open it and use **Edit**. You can also skip In Progress: Scheduled can go straight to Complete.

Open the run and press **Score Run**. The page is **Score Audit Run**. Each question shows its guidance and max score. Enter a whole number from 0 up to that max, a note, and a photo if the bench needs evidence.

The photo is for the condition you found, and later for the condition after the action. Take it at the station, not from a tidy corner that was prepared for the audit. The file must be JPEG, PNG, or WebP, and no larger than 5 MB. The whole workspace shares a photo store of 500 MB by default. When it is full, uploads are refused until an admin frees space or the limit is raised, so do not upload five photos of the same bin.

### Save a draft or complete the run

Under the questions is a checkbox, **Mark run as complete**. It starts unticked.

- **Leave it unticked** to save a draft. **Save Scores** then stores what you have typed, blank questions included, and the run stays open. Come back later and score the rest.
- **Tick it** only when every question has a score and you are sure of them. The page warns that completing locks the run. When you press **Save Scores**, the app asks you to confirm: **Completing locks the run; scores can't be changed. Save and complete this run?** Press **OK** and it stores the scores, sets the run to **Complete**, and locks it. Press **Cancel** and nothing is saved.

If a question is still blank and the box is ticked, the save is refused with "Every checklist item needs a score before the audit can be completed". Untick the box and save again to keep your work.

If you complete a run with a wrong score, you cannot fix it. Start a new run from the same template, score it correctly, and write in its **Notes** which run it replaces and why. Ask a manager to archive the wrong run.

A run started from a template with no questions has nothing to score. Add questions to the template, then open the run's **Score Run** page and press **Backfill from Template**. The run copies the template's active questions, and you can score it.

[↑ Back to TOC](#table-of-contents)

---

## 5. From a low score to an item

The score page records the gap. It does not create the item for you. When a question scores at the bottom of its scale, the auditor opens **Items** and logs what the score means.

Example: "Today's insert bin is the only insert bin on the bench" scores 0. Create an item:

| Field | Value |
|---|---|
| Title | Pack Cell B insert bins mixed |
| Type | Problem / Defect |
| Category | Quality |
| Status | Draft. Move it to **Submitted** after saving ([Module 03](03-improvement-items.md)) |
| Assigned To | Maya Chen |
| Description | Weekly 5S question scored 0. Yesterday's inserts were in reach beside today's bin. See the audit photo. |

Then add an action: "Mark one insert bin for today's SKU and remove the other before the shift." Link is by words and by doing the work. When you write the item, name the template and the date so the history points at the run.

Track the pattern on **Stats → 5S Score Trend**. It shows each month's average score of completed runs, as a percent of the maximum. One bad Friday is a coaching moment. Four bad Fridays are a standard the cell does not believe.

> **From the TPS Guide.** Chapter 6, *5S: Workplace Organisation*, gives the same advice as this section: the app creates nothing automatically, so agree an acceptable minimum per pillar, write it into the question's guidance, and raise an item for each question below it after every run. The run shows one total score, and the 5S Score Trend is one line for the whole workspace. To follow a single pillar, read that pillar's questions on each run.

[↑ Back to TOC](#table-of-contents)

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

[↑ Back to TOC](#table-of-contents)

---

### Exercise 8.2 — Score and respond

The insert-bin question, max score 3, is scored 0. Photo shows two bins. Write the item title, type, the first action title, and the action's assignee. Say what you do with the audit run status when scoring is finished.

<details>
<summary>Answer</summary>

- Item title: Pack Cell B insert bins mixed
- Type: Problem / Defect
- Action title: Leave only today's insert bin at the station
- Assignee: Maya Chen
- Score every question. With all of them scored, tick **Mark run as complete**, press **Save Scores**, and confirm. That one save stores the scores and sets the run to Complete. If any question is still blank, leave the box unticked and save a draft instead.

</details>

[↑ Back to TOC](#table-of-contents)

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

**4.** Luis has scored three of five questions and has to leave for the truck. What does he do before pressing **Save Scores**?

<details>
<summary>Answer</summary>

Nothing extra: **Mark run as complete** starts unticked, so **Save Scores** stores the three scores and the run stays open. If he had ticked it, the save would be refused because two questions are blank.

</details>

**5.** You created a template with five rows, but it shows four checklist items. What happened?

<details>
<summary>Answer</summary>

One row had no pillar or no question. On a new template, such rows are dropped without a warning. Edit the template and add the missing question.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Related modules

- [Module 03 — Improvement items](03-improvement-items.md) is where the low score goes.
- [Module 07 — KPIs and stats](07-kpis-and-stats.md) shows the 5S trend.
- [Module 13 — Governance and sustain](13-governance-and-sustain.md) treats the checklist as standard work.

[↑ Back to TOC](#table-of-contents)

---

**Previous:** [Module 07 — KPIs and stats](07-kpis-and-stats.md)

**Next:** [Module 09 — Root cause](09-root-cause.md)

[Course index](../README.md)

---

&copy; 2026 UncleJS &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
