---
name: writing-user-guides
description: "Use when adding, editing, renaming, or reviewing an in-app end-user guide page in a Laravel app: markdown under docs/guide-*/ shown to signed-in users in a Guide flyout, help panel, or help page. Also use when building or changing a user-facing screen (Filament resource, page, widget, Livewire or Inertia view, navigation item, label) in an app that has docs/guide-*/ folders, so the guide is updated in the same change. Do not use for developer docs, READMEs, specs, ADRs, or code comments."
metadata:
  author: alwayscurious
---
# Writing in-app user guides

How agents and contributors write and edit the end-user guides in a Laravel
app: the markdown manuals shown to signed-in users inside the app (a Guide
flyout, help panel, or `/help` page). Apply `writing-plainly` alongside it:
that skill holds the voice rules and Phrases to cut these guides follow.

The rules come from human editing passes on agent-written guides. Those
passes trimmed the generated chapters, renamed them to match the navigation,
and rewrote them in the screen's own words. The tables show the kind of edit
that was made.

## Where guides live

- **`docs/guide-{audience}/`**, one folder per audience: `docs/guide-admin/`
  for staff, `docs/guide-app/` for customers. An app that keeps guides
  elsewhere names its folders in its `CLAUDE.md` / `AGENTS.md`.
- Every markdown file in a guide folder is shown to users. Developer notes
  about the guides go in `docs/` outside those folders.
- Each guide folder has a `README.md` contents list in navigation order.

## Who reads them

People using the app, with the screen open beside the guide. They want to
know what is on a screen and how to work it. They are not developers.

## When you build or change a feature

Update the guide in the same change as the feature, as part of done.

1. **Find the page.** Match the screen's navigation path to a chapter. A new
   navigation item gets a new chapter (see Structure follows the navigation).
2. **Read the labels from what renders, not from the code you wrote.** Check
   the label each user will see:
   - Filament derives a label from the field or column name when none is set
     (`is_active` renders as **Is active**). Use the rendered text.
   - Labels in `lang/` files, `__()` calls, enum `getLabel()` methods,
     navigation groups, and Blade/Livewire/Inertia views override the field
     name. Follow them to the final string.
   - If you can run the app, open the screen and copy the labels from it.
3. **Edit the sentence that is now wrong.** Don't append a paragraph that
   explains the change.
4. **Rename everywhere.** When a screen or label is renamed, update every
   mention of the old name in every guide folder, in the same change. Grep for
   the old label and the old filename.
5. **Check the result** with the `writing-plainly` checks, then Before you
   remove a sentence.

Guides grow when each feature change adds a paragraph and none removes one.
Before adding a paragraph, check whether the rules below would cut it.

## Structure follows the navigation

- **One chapter per navigation item, numbered in navigation order**
  (`01-getting-started.md`, `02-dashboard.md`, …). When the navigation order
  changes, rename the files to match. When a section of a chapter becomes its
  own navigation item, give it its own chapter.
- **Renumbering is one change.** Update every link to the old filename and the
  guide's `README.md` contents list in the same commit.
- **Open with the navigation path in bold**, then one plain sentence on what
  the screen is: `**Operations → Customers.** The companies you bill.`
- **Link to the section** when the target is one part of a long page:
  `[Settings › Notifications](09-settings.md#notifications)`. Keep links
  relative and inside the same guide folder (an in-app guide viewer usually
  navigates only those).
- When a navigation group is described, list its items in navigation order
  and keep the list current, adding a new group when it ships.

## Name things as the screen does

Use the label exactly as it appears on screen: the button, column, filter,
tab, action, or toggle text. Don't paraphrase it and don't use the underlying
field, column, model, or route name.

| Generated | Edited to |
|---|---|
| The **Trashed** filter | **Deleted records** (the label the filter shows) |
| The stats strip across the top | The stat cards |
| The `is_featured` flag | **Featured** |
| Slide the toggle | Click on each |
| Park one without deleting it | Deactivate one |
| Reading the results | Search results |
| The Revenue cluster | Revenue |

## Say how to get to it

Most sentences added in editing say how to reach or reveal something the
reader can't see yet.

- Where a click leads: "Selecting an order from the list opens its View
  page."
- Where it lives: "use **Impersonate** on the Users list (under
  Operations)".
- How to reveal hidden controls: which columns show by default, and that the
  rest are under the column manager next to the search bar. Do the same for
  reorder: "select the up/down arrow icon to enable reordering, then drag".
- What a chart shows and how to work its legend.
- Who can use it, and who to ask when you can't: "accessible only by
  admins", "If someone on your team needs access, contact an admin".

## Describe the screen

Apply the cuts in `writing-plainly` (Say what is there). Keep what the reader
will run into on screen:

- an action that is blocked: "Deleting a category in use is blocked"
- a control that only appears under a condition: "**Products** (hidden when
  switched off in Settings)"
- what happens next: "you get a notification in the bell menu with a link to
  download the file"

## Leave out internals

Remove anything that describes how the app is built:

- queues, jobs, and batching: "processed in chunks of 100 by a queued job"
- packages, versions, and history: "version 2 replaced the old macros"
- tenancy and data plumbing: which tenant, team, or table owns a record
- storage details: "stored in cents", "default currency USD in config"
- class, model, route, policy, event, and config names

If a page genuinely needs a developer note, put it in one short **For
developers** list at the end of that page, and only there. Developer
documentation belongs in `docs/` outside the guide folders.

## Voice

Follow the voice rules in `writing-plainly`, plus:

- **Second person.** "where the operations team manages customers" becomes
  "where you manage customers".
- **Bold is for on-screen labels** only.

## Before you remove a sentence

Some cuts remove something the reader still needs. Check these first, along
with the same section in `writing-plainly`:

- **Look at both the create and the edit form.** A field hidden on create
  (`->hiddenOn('create')`, `visibleOn('edit')`, a conditional `visible()`)
  can still be on edit.
- **Look with real data.** Some controls only render when a record has the
  data behind them, or for certain roles, permissions, plans, or feature
  flags. Check the conditions in the code before calling a control gone.
- **Keep refusals the reader will hit.** If the screen will reject a
  combination (validation, a blocked bulk action), say so.

## Checklist

Before finishing a change that touches a user-facing screen:

- [ ] The guide page for the screen matches the change, in the same commit.
- [ ] Every label matches the rendered text.
- [ ] Renamed screens, labels, and files are updated in every guide folder,
      including links and each `README.md` contents list.
- [ ] New and edited text passes the `writing-plainly` checks (no em dashes,
      italics for emphasis, or Phrases to cut).
- [ ] No internals outside a **For developers** list.
- [ ] Nothing removed that fails Before you remove a sentence.
