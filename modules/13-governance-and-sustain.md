# Module 13 — Governance and sustain

![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)
![Module](https://img.shields.io/badge/Module-13%20Governance%20and%20sustain-blue)
![Level](https://img.shields.io/badge/Level-Expert-red)
![Author](https://img.shields.io/badge/Author-UncleJS-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

> The new way survives when it is the standard, the board still shows the number, and the workspace is set up so the right people can be assigned. This module is that admin work, and the habit that follows an event.

---

## Learning outcomes

By the end of this module you will be able to:

- Explain standard work and visual management using the screens the app already has
- Create, edit, and archive an area, a team, and a user, change a user's role, and reset a password
- Set up a new workspace as a super admin
- Add, edit, and retire a lookup when the built-in lists are missing a word the cell needs
- Say who can archive each kind of record, and read history when someone asks what changed

[↑ Back to TOC](#table-of-contents)

---

## Table of Contents

- [Learning outcomes](#learning-outcomes)
- [1. Standard work after the event](#1-standard-work-after-the-event)
- [2. Visual management you already have](#2-visual-management-you-already-have)
- [3. Areas and teams](#3-areas-and-teams)
- [4. Users and roles](#4-users-and-roles)
  - [Add a user](#add-a-user)
  - [Edit a user](#edit-a-user)
  - [Reset a password](#reset-a-password)
  - [Suspend or archive](#suspend-or-archive)
  - [Role choice is a sustain decision](#role-choice-is-a-sustain-decision)
- [5. Tenants](#5-tenants)
- [6. Lookups](#6-lookups)
- [7. Archive and history](#7-archive-and-history)
  - [Who can archive what](#who-can-archive-what)
  - [What an archive does](#what-an-archive-does)
  - [History](#history)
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

[↑ Back to TOC](#table-of-contents)

---

## 2. Visual management you already have

Visual management means the abnormal state is obvious without a speech.

| Signal | Where |
|---|---|
| An overdue action | Dashboard → Overdue Actions, and a red due date in the Actions list. Only open actions show: a Complete or Cancelled action never turns red ([Module 04](04-actions.md)) |
| A benefit still Open with no actual | The **Benefits** list: an empty **Actual** with the status beside it. Stats → Benefit Realisation shows how many benefits of each type and unit have an actual and how many are verified ([Module 07](07-kpis-and-stats.md#reading-benefit-realisation)) |
| A waste type that keeps returning | Stats → Waste Heatmap |
| A 5S score that slid | Stats → 5S Score Trend |
| An event still on the books | Dashboard → Active kaizen events. The count is every event that is not archived. Open the event to see whether it is In Progress |
| A KPI on the wrong side of its target | **KPIs**: click the KPI's row and read its trend chart against the target ([Module 07](07-kpis-and-stats.md)) |

Priya does not need a new poster for the improvement system. She needs these pages opened on a rhythm: Luis daily on the dashboard, Priya weekly on Stats. The bench still needs its own visual standard, the marked homes from Module 08, because the app is not mounted above the printer.

[↑ Back to TOC](#table-of-contents)

---

## 3. Areas and teams

Admins see **Areas** and **Teams** under **Admin** in the sidebar.

**New Area** opens a form with **Name**, **Description**, and **Parent area**. Save with **Create Area**. Create **Pack Cell B** before you expect it on a KPI, a value-stream map, a kaizen event, or an audit template. The tenant is the workspace you are signed into. A super admin also gets a **Tenant** field and must pick one.

**Parent area** is optional. Leave it at **None (top level)** for a site-wide area, or pick the area this one sits inside. If Northline has a **Packing Hall** area, set it as the parent of **Pack Cell B**. The picker shows each area with its path, such as **Packing Hall › Pack Cell B**, and the **Areas** list has a **Parent area** column. On the edit form, the area itself and its own sub-areas are left out of the picker, so an area can never sit inside itself.

**New Team** has **Name**, **Description**, and **Team leader**. Save with **Create Team**. Create **Packing** so events and KPIs can name the team, and pick Luis as its **Team leader**. The leader is optional, and only active users of this workspace are offered. The **Teams** list shows the leader in its **Leader** column.

To rename an area or a team, change its description, move an area under another parent, or change a team's leader, press the pencil on its row, edit, and save with **Save Changes**. To retire one, press the archive icon on its row and confirm. Both need an Admin. An area whose parent was archived shows **Archived area** in the Parent area column. Pick a new parent, or **None (top level)**.

A team leader is a name on the team, not a permission. It does not make Luis a manager, and it does not assign him any work. His role does that, under **Users**.

Areas and teams are labels for filters and ownership. They do not assign the work by themselves. **Assigned To** on each record is still a person.

[↑ Back to TOC](#table-of-contents)

---

## 4. Users and roles

### Add a user

**Admin → Users → Add User** opens a form:

| Field | Rule |
|---|---|
| First Name, Last Name | Required |
| Email | Required. It must be unique in this workspace |
| Temporary Password | At least 8 characters |
| Confirm Password | Must match. A mismatch shows "Passwords do not match" and blocks **Create User** |
| Role | Required. **Super Admin** is in the list only when you are a super admin |
| Tenant | Shown only to a super admin, who must pick one |

Save with **Create User**. Create Maya as **Contributor**, Luis as **Manager**, and keep Priya as **Admin**. Tell each person to open **Profile** and change the temporary password. The change requires the current password.

The same email in another workspace is a different user, with its own password and role. Adding Maya to a second site does not move her Northline account.

### Edit a user

On the **Users** list, press the pencil on the person's row. **Edit User** has **First Name**, **Last Name**, **Role**, and **Access**. Save with **Save Changes**. The email is shown in the page header and cannot be changed here.

To change a role, pick the new one under **Role** and save. The app refuses when:

- The person is ranked above you. An admin cannot change a super admin.
- The new role is above your own. An admin cannot make someone a super admin.
- The change would leave the workspace with no active admin.

A role change signs the person out, so their next screen uses the new role. Tell them before you save.

### Reset a password

When someone forgets a password, an admin sets a new one. The **Edit User** page has a **Reset password** card under the form:

1. Type the new password in **New Password**, at least 8 characters, and again in **Confirm New Password**.
2. Press **Reset Password** and confirm.
3. The card shows **Password reset. The user has been signed out.** Give the new password to the person securely, and ask them to change it on **Profile**.

The reset signs the person out of every session. An admin can reset the password of a Manager, Contributor, or Viewer. For another admin, the card says **Only a super admin can reset the password of a user at or above your role.** A super admin can reset anyone's. Nobody resets their own password here: the card points you to **Profile**, which asks for the current password.

### Suspend or archive

**Access** is **Active** or **Suspended**. Suspending a user:

- Signs them out at once.
- Removes them from every **Assigned To** list, so no new work can be given to them.
- Shows them as **Inactive** in the Users list.

The app refuses to suspend the last active admin in the workspace.

Archive is the retirement. On the Users list, press the remove icon on the person's row. The prompt reads "Remove *name* from this tenant?". Confirm, and the person leaves the Users list and every **Assigned To** list, and is signed out. The email address is freed, so it can be used for a new user later. You cannot remove yourself, and the last active admin cannot be removed.

Use **Suspended** to stop a sign-in while the person might return. Use the remove icon when they have left the cell for good. Leaving old names in the list produces items owned by people who will not see them. Before you suspend or remove someone, reassign their open items and actions.

### Role choice is a sustain decision

| If you set | Then |
|---|---|
| Everyone to admin | Lookups and users change without a reason you can explain |
| Maya to viewer | The person closest to the work cannot log the item |
| Luis to contributor | He cannot archive a duplicate, approve or close the root cause and the A3, or verify a benefit |

[↑ Back to TOC](#table-of-contents)

---

## 5. Tenants

A tenant is a workspace. **Tenants** is in the sidebar only for a super admin. It is how a second site gets its own workspace. Northline's Pack Cell B records stay in the Northline workspace. Do not share one workspace across companies to "keep the list short". The boundary is the point.

To set up a new workspace:

1. Open **Tenants** and press **New Tenant**.
2. Fill **Tenant Name** (Northline) and **Workspace Slug** (`northline`). The slug takes lowercase letters, numbers, and hyphens only, and must not be in use. Save with **Create Tenant**.
3. Open **Admin → Users → Add User**. Pick the new workspace in **Tenant**, set the role to **Admin**, and save. That first admin, Priya here, does the rest of the setup from inside the workspace.

To edit a tenant, press the pencil on its row. **Status** is **Active** or **Inactive**. An inactive workspace disappears from the workspace list on the sign-in page, so nobody can sign in to it. Save with **Save Changes**. A super admin cannot deactivate or archive their own workspace, or the one that holds the last active super admin.

A super admin can also move a user to another tenant: **Edit User** shows a **Tenant** field. The app warns that the person's existing records stay behind in the old workspace. Their items and actions do not travel with them. The move fails when the new workspace already has a user with that email.

[↑ Back to TOC](#table-of-contents)

---

## 6. Lookups

**Admin → Lookups** has one tab for each list the forms use:

| Tab | What an admin can do |
|---|---|
| Item types | Add rows. Edit and archive the rows your workspace added |
| Categories | Add rows. Edit and archive the rows your workspace added |
| Benefit types | Add rows. Edit and archive the rows your workspace added |
| Priorities | Read only |
| Impacts | Read only |
| Likelihoods | Read only |
| Waste types | Read only. The eight muda types, plus muri and mura, stay as seeded |

Some lists are not on this page at all: RCA methods, RCA categories, statuses, and roles. Nobody can edit them in the app.

**Add a row.** At the top of an editable tab, fill **Code**, **Label**, and **Sort order**, then press **Add row**. All three are required. The app tidies the code: it trims it, lowercases it, and turns spaces into underscores, so `On Time` is saved as `on_time`. A code that already exists in the workspace is refused with "That code already exists in this workspace".

**System rows** carry a **System** badge and say **Read-only**. They are the seeded rows every workspace shares, and nobody can change them.

**Edit a row your workspace added.** Change **Label**, **Sort**, or the **Active** tick in the row, then press **Save** on that row. Changing a label changes the word people see on old records as well as new ones.

**Retire a row** with **Archive** on that row. There is no confirm. Archive unticks **Active**, so the row drops out of the form pickers. To bring it back, tick **Active** and press **Save**.

Add a benefit type, item type, or category only when people are already mis-coding records. On-time ship has no Delivery benefit type, so the cell either uses **Other** or you add one clear label. If you add ten synonyms for "defect", the waste heatmap cannot split them, because waste types cannot be added. The heatmap uses the locked list. A locked system row keeps the label on the screen. Teach the cell that printed word.

[↑ Back to TOC](#table-of-contents)

---

## 7. Archive and history

Archive is for duplicates and tests. Use status **Closed** or **Complete** for work that finished.

### Who can archive what

The **Archive** button appears only for the roles below. All but one ask you to confirm first.

| Role needed | Records | Where the button is | Confirm? |
|---|---|---|---|
| Manager or above | Items, actions, root-cause records, waste observations, A3 reports, 5S audit runs | The record's own page | Yes |
| Manager or above | KPIs | The KPI's edit page | Yes |
| Manager or above | Value-stream maps | The map's **Edit Details** page, not the canvas | Yes |
| Manager or above | Benefits | The benefit's page | Yes |
| Manager or above | KPI entries | **Archive** on the entry's row under the KPI's chart | Yes |
| Manager or above | Kaizen events | The event's page | Yes |
| Manager or above | 5S audit templates | The template's page | Yes |
| Admin or above | Areas and teams | The icon on the row in **Areas** or **Teams** | Yes |
| Admin or above | Users | The remove icon on the row in **Users** | Yes |
| Admin or above | Lookup rows your workspace added | **Archive** on the row in **Lookups** | **No.** Tick **Active** and **Save** to undo |
| Super admin | Tenants | The icon on the row in **Tenants** | Yes |

A contributor or viewer sees no Archive button anywhere. If Maya finds a duplicate, she tells Luis.

### What an archive does

The row stays in the database, with the time and the person who archived it. It leaves the lists, the pickers, and the dashboard counts, and updates to it are refused. There is no restore button. That is why archive is for mistakes, not for finished work: a finished item that is **Closed** stays in the list and in the counts that tell the story.

Two archives do something different. Archiving a user also frees the email address and signs the person out. Archiving a lookup row only unticks **Active**, and you can tick it again.

### History

The **History** card on an item has four columns: **When**, **Action**, **By**, and **Change**. Action is a plain word such as **Created**, **Updated**, **Status changed**, **Reassigned**, or **Archived**. **By** names the person who saved it. **Change** lists the fields that changed, old value to new, with statuses by name. When someone typed a **Reason / note** with a status change, it shows under the change as **Note:**. So when Luis asks "who moved this to Verified, and why?", History answers both, if the reason was written. Make the reason a habit for Rejected, On Hold, and Closed.

History is the app's memory. It supports an honest look back at whether the process of improvement itself is working.

Sign-in failures are limited, sessions end at sign-out, and one workspace cannot read another's items. Those controls matter because the history is only useful if the people in it are the people who were supposed to be there.

[↑ Back to TOC](#table-of-contents)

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

[↑ Back to TOC](#table-of-contents)

---

### Exercise 13.2 — Set up the cell

Priya is preparing an empty workspace. List the admin records she creates before Maya logs the first item, and the role on Maya's user.

<details>
<summary>Answer</summary>

Area: Pack Cell B, saved with Create Area, with a Parent area such as Packing Hall if the site has one. Users: Maya Chen, role Contributor, saved with Create User, temporary password she will change on Profile, and Luis as Manager when he is not already a user. Team: Packing, saved with Create Team, with Luis as Team leader. Create the users before the team, because the leader picker lists only existing active users. Add a lookup only for an item type, a category, or a benefit type that the cell is already mis-coding, with a code, a label, and a sort order. Then Maya can be chosen as Assigned To. If the workspace itself does not exist yet, a super admin creates the tenant first and adds Priya as its first Admin.

</details>

[↑ Back to TOC](#table-of-contents)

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

An admin, under Lookups, can add a benefit type, an item type, or a category, and can later edit or archive the rows the workspace added. System rows stay locked, and so do the whole priorities, impacts, likelihoods, and waste types tabs.

</details>

**3.** What happens to an archived item when someone tries to edit it?

<details>
<summary>Answer</summary>

The update is refused. The record stays so the history remains.

</details>

**4.** Maya finds a duplicate benefit on her item. Can she archive it, and what should the person who does it know first?

<details>
<summary>Answer</summary>

No. Archiving a benefit needs a manager or above, so she asks Luis. He should open both benefits and archive the one with the wrong or missing numbers. The app asks **Archive this benefit?** before it acts, and there is no restore button, so he reads the page before he confirms.

</details>

[↑ Back to TOC](#table-of-contents)

---

## Related modules

- [Module 02 — Navigating the app](02-navigating-the-app.md) names the roles this module assigns.
- [Module 08 — 5S audits](08-five-s-audits.md) is the weekly check of the standard.
- [Module 14 — Capstone](14-capstone.md) uses this module as the last step of the case.

[↑ Back to TOC](#table-of-contents)

---

**Previous:** [Module 12 — Kaizen events](12-kaizen-events.md)

**Next:** [Module 14 — Capstone](14-capstone.md)

[Course index](../README.md)

---

&copy; 2026 UncleJS &mdash; Licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([LICENSE.md](../LICENSE.md)).
