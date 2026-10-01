# Module 13 — Governance and sustain

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-13%20Governance%20and%20sustain-blue)
![Level](https://img.shields.io/badge/Level-Expert-red)
![Author](https://img.shields.io/badge/Author-UncleJs-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> The new way survives when it is the standard, the board still shows the number, and the workspace is set up so the right people can be assigned. This module is that admin work, and the habit that follows an event.

---

## Learning outcomes

By the end of this module you will be able to:

- Explain standard work and visual management using the screens the app already has
- Create an area, a team, and a user
- Add a lookup when the built-in lists are missing a word the cell needs
- Archive on purpose, and read history when someone asks what changed

[↑ Back to index](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. Standard work after the event](#1-standard-work-after-the-event)
- [2. Visual management you already have](#2-visual-management-you-already-have)
- [3. Areas and teams](#3-areas-and-teams)
- [4. Users and roles](#4-users-and-roles)
- [5. Lookups](#5-lookups)
- [6. Archive and history](#6-archive-and-history)
- [Exercises](#exercises)
  - [Exercise 13.1 — Where the new standard lives](#exercise-131--where-the-new-standard-lives)
  - [Exercise 13.2 — Set up the cell](#exercise-132--set-up-the-cell)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## 1. Standard work after the event

Standard work is the current best method, written where the work is done, and replaced when a better method is verified. It is the baseline you improve from. There is no Standard Work page in the app. The sustain step uses the records you already know:

| Piece of the standard | Where it lives |
|---|---|
| The insert check, in words a packer can follow | The A3 follow-up, and a 5S question on the weekly template |
| The Friday volume cap | An action that is Complete, plus a line in the item description, plus the person in planning who owns the release rule |
| The number that tells you the standard is holding | The KPI entries for on-time ship and repacks |
| The proof the last change worked | The verified benefit |

When the insert check improves, you edit the 5S guidance and the A3 follow-up. A standard nobody is allowed to change becomes stale. A standard with no written check becomes a memory.

The three elements to keep in mind, even without a dedicated screen, are the sequence (what Maya does before the label prints), the time (the queue you are willing to tolerate), and the stock at the station (only today's inserts). If one of those is missing, the Friday shift will invent its own.

[↑ Back to index](#table-of-contents)

---

## 2. Visual management you already have

Visual management means the abnormal state is obvious without a speech.

| Signal | Where |
|---|---|
| An overdue action | Dashboard → Overdue Actions |
| A benefit still Open with no actual | The benefit badge, and Stats → Benefit Realisation |
| A waste type that keeps returning | Stats → Waste Heatmap |
| A 5S score that slid | Stats → 5S Score Trend |
| An event still on the books | Dashboard → Active kaizen events. The count is every event that is not archived. Open the event to see whether it is In Progress |
| A KPI on the wrong side of its target | The KPI's entries against Target Value and Direction |

Priya does not need a new poster for the improvement system. She needs these pages opened on a rhythm: Luis daily on the dashboard, Priya weekly on Stats. The bench still needs its own visual standard, the marked homes from Module 08, because the app is not mounted above the printer.

[↑ Back to index](#table-of-contents)

---

## 3. Areas and teams

Admins see **Areas** and **Teams** in the sidebar.

**New Process Area** asks for a name and a description. Save with **Create Area**. Create **Pack Cell B** before you expect it on a KPI, a value-stream map, a kaizen event, or an audit template. The tenant is the workspace you are signed into. A super admin can choose a different tenant on that form.

**New Team** is the same shape. Save with **Create Team**. Create **Packing** so events and KPIs can name the team.

Areas and teams are labels for filters and ownership. They do not assign the work by themselves. **Assigned To** on each record is still a person.

[↑ Back to index](#table-of-contents)

---

## 4. Users and roles

**Admin → Users → Add User** asks for first name, last name, email, a temporary password of at least 8 characters, a role, and, for a super admin, the tenant. Save with **Create User**.

Create Maya as **Contributor**, Luis as **Manager**, and keep Priya as **Admin**. Tell each person to open **Profile** and change the temporary password. The change requires the current password.

On the user, **Access** is **Active** or **Suspended**. Suspending signs that person out. The app refuses to suspend the last active admin in the workspace. Archive is a separate retirement: the row stays, and the person leaves the Assigned To list. Use **Suspended** to stop a sign-in while the person might return. Use **Archive** when they have left the cell.

Role choice is a sustain decision:

| If you set | Then |
|---|---|
| Everyone to admin | Lookups and users change without a reason you can explain |
| Maya to viewer | The person closest to the work cannot log the item |
| Luis to contributor | He cannot archive a duplicate |

When someone leaves the cell, suspend them and then archive the user if they should disappear from **Assigned To**. Leaving old names in the list produces items owned by people who will not see them.

**Tenants**, visible to super admins, is how a second site gets its own workspace. Northline's Pack Cell B records stay in the Northline workspace. Do not share one workspace across companies to "keep the list short". The boundary is the point.

[↑ Back to index](#table-of-contents)

---

## 5. Lookups

**Admin → Lookups** shows the lists the forms use:

| List | What an admin can do |
|---|---|
| Item types | Add a row |
| Categories | Add a row |
| Benefit types | Add a row. A new row needs a code, a label, and a sort order |
| Priorities | Read only. The system list stays locked |
| Impacts | Read only |
| Likelihoods | Read only |
| Waste types | Read only. The eight muda types, plus muri and mura, stay as seeded |

Add a benefit type, item type, or category only when people are already mis-coding records. On-time ship has no Delivery benefit type, so the cell either uses **Other** or you add one clear label. If you add ten synonyms for "defect", the waste heatmap cannot split them, because waste types cannot be added. The heatmap uses the locked list.

Changing a label on a row you added changes the word people see on old records as well as new ones. A locked system row keeps the label on the screen. Teach the cell that printed word.

[↑ Back to index](#table-of-contents)

---

## 6. Archive and history

Archive is available to managers and above on the records that support it. The button asks you to confirm. The row remains, with an archived time, and updates are refused afterward. Use it for duplicates and for tests. Use status **Closed** or **Complete** for work that finished.

History on an item shows the sequence of changes: created, updated, status changed, assigned. When Luis asks "who moved this to Verified?", open **History** on the item. That trail is the app's memory. It supports an honest look back at whether the process of improvement itself is working.

Sign-in failures are limited, sessions end at sign-out, and one workspace cannot read another's items. Those controls matter because the history is only useful if the people in it are the people who were supposed to be there.

[↑ Back to index](#table-of-contents)

---

## Exercises

### Exercise 13.1 — Where the new standard lives

The insert check is adopted. Name four places in the app that should mention it a month later, and what each place is for.

<details>
<summary>Answer</summary>

1. A3 follow-up — the decision and what remains.
2. 5S template question and guidance — the weekly check at the bench.
3. KPI entries for repacks — whether the standard still holds.
4. The verified benefit — the evidence from the trial. The item, once closed, remains the record of why the standard changed.

</details>

[↑ Back to index](#table-of-contents)

---

### Exercise 13.2 — Set up the cell

Priya is preparing an empty workspace. List the admin records she creates before Maya logs the first item, and the role on Maya's user.

<details>
<summary>Answer</summary>

Area: Pack Cell B, saved with Create Area. Team: Packing, saved with Create Team. User: Maya Chen, role Contributor, saved with Create User, temporary password she will change on Profile. Luis as Manager when he is not already a user. Add a lookup only for an item type, a category, or a benefit type that the cell is already mis-coding. Then Maya can be chosen as Assigned To.

</details>

[↑ Back to index](#table-of-contents)

---

## Quiz

**1.** Where is the standard-work document stored as its own module?

<details>
<summary>Answer</summary>

It is not. The standard lives in the A3 follow-up, the 5S questions, the KPI, and the verified benefit.

</details>

**2.** Who can add a benefit type, and which lookup lists stay locked?

<details>
<summary>Answer</summary>

An admin, under Lookups, can add a benefit type, an item type, or a category. Priorities, impacts, likelihoods, and waste types stay locked.

</details>

**3.** What happens to an archived item when someone tries to edit it?

<details>
<summary>Answer</summary>

The update is refused. The record stays so the history remains.

</details>

[↑ Back to index](#table-of-contents)

---

## Related modules

- [Module 02 — Navigating the app](02-navigating-the-app.md) names the roles this module assigns.
- [Module 08 — 5S audits](08-five-s-audits.md) is the weekly check of the standard.
- [Module 14 — Capstone](14-capstone.md) uses this module as the last step of the case.

[↑ Back to index](#table-of-contents)

---

**Previous:** [Module 12 — Kaizen events](12-kaizen-events.md)

**Next:** [Module 14 — Capstone](14-capstone.md)

[Course index](../README.md)

---

&copy; 2026 UncleJs &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
