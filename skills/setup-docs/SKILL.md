---
name: setup-docs
description: "Map this repository's documentation structure (doc folders, ADRs, user guides, audiences) and write it into CLAUDE.md or AGENTS.md so agents keep the docs current. Use only when the user explicitly invokes setup-docs."
disable-model-invocation: true
metadata:
  author: alwayscurious
---
# Set up docs

Run once per repository. It writes the instructions that make agents apply `writing-repo-docs` on every change.

Type: technical

## 1. Map the repo

Read the structure as Read the structure first in `writing-repo-docs` describes, and note:

- the developer doc folder and its index
- the ADR folder, its format, and the last number used
- user guide folders and their target audience (if specified)
- `README.md`, `CHANGELOG.md`, and `UPGRADING.md`, and whether they exist

## 2. Confirm

Report finding to users via a short list and ask clarifying questions if needed. Do not create folders unless specified.

## 3. Write the instructions

Add this section to `CLAUDE.md` or `AGENTS.md` (whichever the repo uses, `AGENTS.md` if neither exists), filled in from step 1. Leave out lines for things the repo doesn't have. If a section from an earlier run is there, replace it.

```markdown
## Documentation

- Developer docs: `docs/`. ADRs: `docs/adr/` (Nygard format).
- User guides: `docs/guide-admin/` (staff), `docs/guide-app/` (customers). These are end-user manuals, not developer docs.
- A change is not done until the docs it affects match, in the same change. Activate the `writing-repo-docs` skill before adding or editing a doc.
- Before changing something an accepted ADR covers, activate `writing-adrs`.
- Write all prose for people with the `writing-plainly` skill.
```

## 4. Report

Tell the user which file you changed and show the section.
