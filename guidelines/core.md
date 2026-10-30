## writeme (alwayscurious/writeme)

How agents working in this app write prose and keep its documentation current.

### Writing for people

- Activate the `writing-plainly` skill before writing or editing prose people will read: docs,
  changelogs, PR descriptions, commit messages, UI copy. No em dashes in new or edited text.

### Documentation

- A change is not done until the docs it affects match, in the same change. Before adding or
  editing a doc, activate the `writing-repo-docs` skill.
- Before changing something an accepted ADR covers, or recording a decision, activate the
  `writing-adrs` skill.

### In-app user guides

- `docs/guide-*/` folders (or the guide folders this file names instead) are end-user manuals
  shown to signed-in users inside the app, not developer documentation.
- Before adding or editing a guide page, activate the `writing-user-guides` skill.
- A change to a screen users see is not done until its guide page matches, in the same change:
  use the on-screen labels, describe the screen rather than the reasoning, and fix the sentence
  that is now wrong instead of appending a paragraph.
