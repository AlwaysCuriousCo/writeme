---
name: writing-repo-docs
description: "Use when asked to create, update, or reorganize documentation in a repository, and when building or changing a feature, command, config option, API, or architecture whose documentation must change with it. Covers reading the repo's existing doc structure, choosing which document a change belongs in (README, developer docs, ADR, user guide, changelog), and keeping docs current as part of done. Do not use for code comments or docblocks."
metadata:
  author: alwayscurious
---
# Writing repo docs

How to add and maintain documentation in a repository so it fits the structure already there. Apply `writing-plainly` to every sentence you write. For an architecture decision, also apply `writing-adrs`.

Type: technical

## Read the structure first

Before writing, find out where this repo keeps each kind of document. In order:

1. **Agent instructions.** `CLAUDE.md`, `AGENTS.md`, or similar may name doc folders, audiences, and conventions. They override everything below.
2. **The doc tree.** List `docs/` (or `doc/`) and read its index or `README.md`. Note how files are named and numbered.
3. **ADRs.** Look for `docs/adr/`, `docs/decisions/`, `doc/adr/`, `doc/architecture/decisions/`, or an `.adr-dir` file naming the folder. Read the index, then any ADR whose title touches the area you're changing.
4. **User guides.** Folders such as `docs/guide-*/` are end-user manuals, not developer docs.
5. **Root files.** `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, and `UPGRADING.md`.

Follow the conventions you find: file naming, numbering, heading style, front matter, and link style. If there is no structure yet, ask before creating one, then use the defaults in Where things go.

## Where things go

| Change | Document |
|---|---|
| How to install, configure, or start using it | `README.md` |
| How a part works, how to develop or operate it | Developer docs in `docs/` |
| A decision between options with lasting consequences | A new ADR (`writing-adrs`) |
| A screen users see in the app | The user guide page for that screen, if the repo has user guides |
| Anything a user or integrator would notice in a release | `CHANGELOG.md`, under Unreleased |
| A breaking change and how to move past it | `UPGRADING.md`, or the changelog entry if there is none |

One fact lives in one place. Link to it from elsewhere instead of repeating it.

## When you build or change a feature

Updating the docs is part of the change, in the same commit.

1. **List what the change affects.** New or renamed commands, options, config keys, environment variables, routes, screens, defaults, and behavior a user would notice.
2. **Find every mention.** Grep the doc tree for each old name and value.
3. **Edit the sentence that is now wrong.** Don't append a paragraph that explains the change. Docs grow when each change adds a paragraph and none removes one.
4. **Check the change against accepted ADRs.** If it contradicts one, say so to the user and propose a new ADR that supersedes it. Don't edit the old ADR's decision.
5. **Add new docs only where Where things go says to.**
6. **Check the result** with `writing-plainly`.

## Writing a page

- **Lead with what the reader came for.** The first sentence says what the page covers. No preamble.
- **Name things exactly as the code or screen does**: the command, flag, option, or label, in code format or bold as the repo already does.
- **Show the real thing.** Use commands, config, and output copied from the repo, not invented ones.
- **Cover every environment.** Where a path or value differs per environment, write a placeholder such as `infra/envs/<env>/`. Don't name one environment as if it were the only one.
- **Link with relative paths** to other docs in the repo.

## Checklist

- [ ] The repo's structure and conventions were read before writing.
- [ ] Every doc the change affects is updated in the same change.
- [ ] Old names and values are gone from every doc.
- [ ] Nothing contradicts an accepted ADR without a superseding one proposed.
- [ ] The text passes the `writing-plainly` checks.
