# Module 02 — Navigating the app

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-02%20Navigating%20the%20app-blue)
![Level](https://img.shields.io/badge/Level-Beginner-green)
![Author](https://img.shields.io/badge/Author-UncleJS-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> The sidebar is a map of the improvement system. This module shows where you sign in, what your role allows, and which group holds which work.

---

## Learning outcomes

By the end of this module you will be able to:

- Sign in to the correct workspace
- Read the five roles and what each may do
- Find Dashboard, Stats, and the work, analysis, event, and performance groups
- Open the TPS Guide, the glossary, and your profile
- Page through lists, and recover from an expired session or an edit conflict

[↑ Back to TOC](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [Before you sign in](#before-you-sign-in)
- [1. Sign in to a workspace](#1-sign-in-to-a-workspace)
- [2. Roles](#2-roles)
- [3. The sidebar](#3-the-sidebar)
  - [Overview](#overview)
  - [Work Items](#work-items)
  - [Analysis](#analysis)
  - [Events & Audits](#events--audits)
  - [Performance](#performance)
  - [Guide, glossary, and profile](#guide-glossary-and-profile)
  - [Admin](#admin)
- [4. Lists, saves, and your session](#4-lists-saves-and-your-session)
- [5. A five-minute morning pass](#5-a-five-minute-morning-pass)
- [Exercises](#exercises)
  - [Exercise 2.1 — Who may do it](#exercise-21--who-may-do-it)
  - [Exercise 2.2 — Point at the page](#exercise-22--point-at-the-page)
- [Quiz](#quiz)
- [Related modules](#related-modules)

---

## Before you sign in

This course is not the app. Open the address the person who runs the app gave you. The app's repository is [UncleJS/application_kaizen](https://github.com/UncleJS/application_kaizen).

A fresh install does not contain Northline, Pack Cell B, Maya, Luis, or Priya. A super admin creates the workspace. An admin inside that workspace then creates the records in the setup box later in this module: area **Pack Cell B**, team **Packing**, Maya Chen as Contributor, and Luis Ortega as Manager. Each person changes the temporary password on **Profile**.

Use the workspace you were given. The case still uses the Pack Cell B titles when that workspace is not named Northline.

[↑ Back to TOC](#table-of-contents)

---

## 1. Sign in to a workspace

Open the sign-in page. The form is labelled **Sign in** and asks for three things. The sun or moon button at the top right of the page switches between the dark and light theme.

| Field | What you enter |
|---|---|
| Workspace | The workspace you were given. In this case it is called Northline |
| Email | Your user |
| Password | At least 8 characters |

The workspace is the boundary. Maya's Pack Cell B items stay in Northline. Another company's records do not appear in her lists.

After eight failed attempts in fifteen minutes, sign-in pauses for that email, workspace, and network address. The message reads **Too many login attempts** and says how many seconds to wait. After five failures for one email in a workspace, each further try from an address that has already failed must wait longer than the last, up to fifteen minutes. A successful sign-in clears the count for your address.

A session lasts eight hours unless whoever runs the app set a different length. [Section 4](#4-lists-saves-and-your-session) shows what happens when it ends. Use **Sign out** at the bottom of the sidebar when you leave a shared computer. Signing out revokes the session.

If you land in the wrong workspace, sign out and choose the workspace again. Your role is per workspace. Priya can be an admin in Northline and a viewer somewhere else. The same email in two workspaces is two separate users, each with its own password and role. Changing the password in Northline does not change it anywhere else.

[↑ Back to TOC](#table-of-contents)

---

## 2. Roles

Your name and role badge show at the bottom of the sidebar when it is expanded. The badge shows the role name, such as **Contributor** or **Super Admin**. The roles, from widest access to narrowest, are:

| Role | What it is for |
|---|---|
| Super Admin | Creates and manages workspaces (tenants) |
| Admin | Users, areas, teams, and lookups inside the workspace |
| Manager | Contributor work, plus archive |
| Contributor | Creates and updates items, actions, and the other work records |
| Viewer | Reads lists and records |

Maya is a contributor. She can log the late-shipment item and her own actions. She cannot archive that item, and she cannot add a user. Luis, as manager, can archive a record that was logged in error. Priya, as admin, creates the Pack Cell B area, the Packing team, and Maya's user before the cell starts logging.

A viewer who tries to create an item is refused. That is the app protecting the record from someone who was only invited to look.

[↑ Back to TOC](#table-of-contents)

---

## 3. The sidebar

The brand mark is 改善 and the word Kaizen. Next to it is the sun or moon button that switches between the dark and light theme. The app starts dark and remembers your choice in this browser. When the sidebar is collapsed, the button moves to the bottom, above **Sign out**.

Collapse the sidebar with the panel control if you want icons only. Every group starts closed the first time you use the app. Click a group name to open or close it. The app remembers which groups you left open in this browser, so the sidebar looks the same the next time you open it. **Collapse all** closes every group, and that is remembered too. Search is on Items, Actions, Benefits, Waste, Root Cause, A3 Reports, Kaizen Events, 5S Audits, and KPIs. Type part of a title, such as Pack Cell B, to narrow those rows. Benefits and Waste search the description, not a title, so Pack Cell B finds a benefit only when its description says Pack Cell B. Value Stream, Dashboard, Stats, and the admin pages are browsed without a search box.

### Overview

| Page | Use it for |
|---|---|
| Dashboard | Your open items, overdue actions, one count of all open items (the card titled **Open by type**), and kaizen events that are not archived |
| Stats | The longer picture: items opened against closed, benefits, causes, waste, actions, 5S scores, and who owns the work |

**Open** on Dashboard means not **Closed**. **My open items** and **Open by type** count every item that has not reached Closed, so Draft, Rejected, On Hold, and Verified items are all in those numbers. A rejected item leaves the count when someone moves it to **Closed**. Read **Items by Status** when you need the split.

Each of the four cards is a link. **My open items** opens Items filtered to your own items. **Overdue actions** opens Actions with the **Overdue** box ticked. **Open by type** opens Items. **Active kaizen events** opens Kaizen Events.

**Active kaizen events** counts every event that has not been archived. Planned, In Progress, Complete, and Cancelled all stay in that count until someone archives the event. Open the event to read its status.

Below the four cards, Dashboard also shows **My Items**, **Overdue Actions**, **Items by Status**, **Team Workload** (open items per person), **Upcoming Due** (due today or within the following 14 days), and **Recent Activity**. Module 07 reads the board in detail.

Dashboard is today's board. Stats is the check across the workspace.

### Work Items

| Page | Use it for |
|---|---|
| Items | Ideas, problems, incidents, and the rest of the improvement backlog |
| Actions | Tasks, including the ones that are overdue |
| Benefits | Baseline, target, actual, and verification |

### Analysis

| Page | Use it for |
|---|---|
| Root Cause | Problem statement, five whys, and fishbone |
| Waste | Muda, muri, and mura observations |
| A3 Reports | The one-page story, with print |

### Events & Audits

| Page | Use it for |
|---|---|
| Kaizen Events | A dated burst and the items linked to it |
| 5S Audits | Templates and scored runs |

### Performance

| Page | Use it for |
|---|---|
| KPIs | Definitions and the entries you add over time |
| Value Stream | Current-state and future-state maps |

### Guide, glossary, and profile

**TPS Guide** opens the longer reading inside the app. **Glossary** opens the in-app word list. This course has its own [glossary](../GLOSSARY.md) aimed at the lessons.

**Profile** has two cards. **Personal Information** lets you change your first and last name, saved with **Save Changes**. Email and role are shown but cannot be changed there. Profile does not show the workspace. **Change Password** needs the current password, and the new one must be at least 8 characters and match the confirmation.

Changing your password ends every session you have, including this one. After **Password changed.** appears, the next click opens the **Session expired** box. Sign in there with the new password.

### Admin

Admins see **Users**, **Areas**, **Teams**, and **Lookups**. Super admins also see **Tenants**. [Module 13](13-governance-and-sustain.md) is the full setup lesson. Until those records exist, the Assigned To, Area, and Team lists on later forms are empty.

Priya sets the workspace up before anyone logs:

| Record | What she saves | Button |
|---|---|---|
| Area | Pack Cell B | **Create Area** |
| Team | Packing | **Create Team** |
| User | Maya Chen, role Contributor | **Create User** |
| User | Luis Ortega, role Manager, if he is not already a user | **Create User** |

Each person then opens **Profile** and changes the temporary password. Later modules that ask for an area or a team assume this box is done.

[↑ Back to TOC](#table-of-contents)

---

## 4. Lists, saves, and your session

Three behaviours show up on every page.

**Lists come 25 rows at a time.** Use **Previous** and **Next** under the table to move between pages. On a list whose column headings show a sort arrow, clicking a heading sorts the whole list, not only the page you are looking at, and takes you back to the first page. Click the same heading again to reverse the order. To find one record, type part of its title in the search box.

**Someone else saved first.** Two people can open the same record. If Luis saves an item after Maya opened it, Maya's save is refused and a banner reads **Changed by someone else**. Her typing stays in the form. Copy anything she wants to keep, press **Reload** to load Luis's version, then make her change again and save.

**Your session ended.** When the session runs out, the next thing you do opens a **Session expired** box over the page. It shows your email and workspace. Type your password and press **Sign in**. The page underneath stays as it was, including anything you typed and had not saved, so you can save it now. **Sign in as someone else** leaves the page instead.

[↑ Back to TOC](#table-of-contents)

---

## 5. A five-minute morning pass

Luis can run the cell's morning check from Overview:

1. Open **Dashboard**.
2. Read **Overdue Actions**. Anything past its due date is red enough to ask about today. Click the **Overdue actions** card for the full list.
3. Read **My Items** and the **Open by type** count.
4. Open **Kaizen Events** and read the status. The Dashboard count includes every event that is not archived, so a Planned or Complete event still adds to the number.
5. Once a week, open **Stats** and look at benefit realisation and the 5S trend.

That pass is visual management for the improvement system itself. The work of the cell is still on the bench. The board tells you which improvement is stuck.

[↑ Back to TOC](#table-of-contents)

---

## Exercises

### Exercise 2.1 — Who may do it

For each action, name the lowest role that should do it: viewer, contributor, manager, admin, or super admin.

1. Read the Pack Cell B item.
2. Create the item.
3. Archive a duplicate item.
4. Add Maya as a user.
5. Create a second workspace for another site.

<details>
<summary>Answer</summary>

1. Viewer.
2. Contributor.
3. Manager.
4. Admin.
5. Super admin.

</details>

[↑ Back to TOC](#table-of-contents)

---

### Exercise 2.2 — Point at the page

Write the sidebar group and the page name for each need.

1. See which of Luis's actions are late.
2. Score the bench against a 5S checklist.
3. Draw the pack flow.
4. Read the philosophy chapter inside the app.
5. Change your password.

<details>
<summary>Answer</summary>

1. Overview → Dashboard (Overdue Actions), or Work Items → Actions.
2. Events & Audits → 5S Audits.
3. Performance → Value Stream.
4. TPS Guide.
5. Profile → Change Password.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Quiz

**1.** What do you select before email and password?

<details>
<summary>Answer</summary>

Workspace. That choice is the tenant whose records you will see.

</details>

**2.** Which role can create an item and cannot archive it?

<details>
<summary>Answer</summary>

Contributor.

</details>

**3.** Which Overview page is the daily board, and which is the trend board?

<details>
<summary>Answer</summary>

Dashboard is the daily board. Stats is the trend board.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Related modules

- [Module 01 — Kaizen and the app](01-kaizen-and-the-app.md) is why these pages exist.
- [Module 13 — Governance and sustain](13-governance-and-sustain.md) is the admin setup.
- [Module 07 — KPIs and stats](07-kpis-and-stats.md) reads Dashboard and Stats as measures.

[↑ Back to TOC](#table-of-contents)

---

**Previous:** [Module 01 — Kaizen and the app](01-kaizen-and-the-app.md)

**Next:** [Module 03 — Improvement items](03-improvement-items.md)

[Course index](../README.md)

---

&copy; 2026 UncleJS &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
