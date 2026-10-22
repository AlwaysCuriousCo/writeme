---
name: writing-adrs
description: "Use when reading, writing, or superseding an architecture decision record (ADR), and when a change is about to alter something an ADR covers: a framework, data store, boundary, protocol, dependency, or convention. Covers finding the repo's ADR folder and format, checking a change against accepted decisions, numbering, status, and superseding. Do not use for design docs, RFC drafts, or specs that record no decision."
metadata:
  author: alwayscurious
---
# Writing ADRs

How to read and write architecture decision records. An ADR records one
decision, its context, and its consequences, at the time it was made. Apply
`writing-plainly` to every sentence you write.

## Find the ADRs

Look for `docs/adr/`, `docs/decisions/`, `doc/adr/`,
`doc/architecture/decisions/`, or an `.adr-dir` file naming the folder. An
app's `CLAUDE.md` / `AGENTS.md` may name another. Read the index if there is
one, then the most recent two or three ADRs to learn the format.

Match what you find:

- **Format.** Most repos use the Nygard sections (Status, Context, Decision,
  Consequences) or MADR (adds Considered Options and Decision Outcome). Use
  the template file if the folder has one.
- **Filenames.** Usually `NNNN-kebab-title.md` with a zero-padded number.
  Take the next free number.
- **Status values.** Usually Proposed, Accepted, Deprecated, and Superseded.

If the repo has no ADRs, ask before starting a folder. The default is
`docs/adr/` with the Nygard sections and `0001-record-architecture-decisions.md`
as the first record.

## Read before you change

Before changing something an ADR covers, read it.

- **Accepted** ADRs are current. A change that goes against one needs a new
  ADR that supersedes it. Tell the user before writing code that contradicts
  it.
- **Superseded** ADRs link to their replacement. Follow the link and read
  that one.
- **Deprecated** ADRs no longer apply and have no replacement.

## When a change needs an ADR

Write one when the change picks between real options and is costly to undo:
a framework, data store, service boundary, protocol, major dependency, or a
convention every contributor must follow. Don't write one for a routine
change, a bug fix, or a choice the codebase already made.

## Writing one

- **Title**: the decision, as a short imperative: "Use Postgres for event
  storage", not "Database discussion".
- **Status**: Proposed, unless the user says the decision is made.
- **Context**: the forces at the time: requirements, constraints, and what
  exists now. Facts only.
- **Decision**: one paragraph, starting "We will…".
- **Consequences**: what becomes easier and what becomes harder, including
  the costs. An ADR with no downsides is missing some.
- **Options considered** (if the format has them): each real option and why
  it lost, in a sentence or two. Don't invent options to pad the list.

Use only facts from the conversation, the code, and the repo. If the user
hasn't said why an option lost, ask rather than supply a reason.

## Changing ADRs

- Don't rewrite the decision, context, or consequences of an accepted ADR.
  Typos and broken links are fine to fix.
- **To replace a decision**, write a new ADR. Set the old one's status to
  `Superseded by [NNNN](NNNN-title.md)`, and give the new one a line saying
  which ADR it supersedes.
- Update the folder's index or `README.md` in the same change.

## Checklist

- [ ] The repo's ADR folder, format, and numbering were followed.
- [ ] The change was checked against every accepted ADR covering the area.
- [ ] Context and options come from the repo or the user, not invention.
- [ ] Consequences include the costs.
- [ ] A superseded ADR links to its replacement, and the index is updated.
- [ ] The text passes the `writing-plainly` checks.
