---
name: writing-repo-docs
description: "Use when asked to create, update, or reorganize documentation in a repository, and when building or changing a feature, command, config option, API, or architecture whose documentation must change with it. Covers reading the repo's existing doc structure, choosing which document a change belongs in (README, developer docs, ADR, user guide, changelog), writing user guides to a screen in an app, and keeping docs current as part of done. Do not use for code comments or docblocks."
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

## Writing a user guide

A user guide page covers one screen in an app. Its reader is already signed in and on that screen, with its controls in front of them. The guide covers what the screen doesn't tell them.

### Keep

- Where to find the screen or control.
- Anything the reader can't get back later, such as codes or a token shown once, and where to save them.
- Values the screen doesn't show, such as the address, connection type, or header another tool needs.
- Limits that change what the reader decides: what their role covers, an add-on it needs, whether it is read-only.
- The team's own rule where the screen allows anything, such as a maximum expiry date.

### Cut

- **Steps the reader took to reach the screen.** A guide to the profile page doesn't explain signing in.
- **Steps the screen walks the reader through.** Keep where the control is and the one step the screen won't repeat.
- **Field-by-field descriptions of a form whose labels explain themselves**, such as name, email, and password.
- **A field with only one option.**
- **A list of everything a feature can read or do**, when one sentence on its scope covers what the reader needs.
- **UI that announces itself**, such as a banner with a date, or an expired date shown in red.
- **A separate section for an action one clause covers.**

### Examples

From a person's edit of an agent-written guide to a profile page.

Two-factor, before:

```
1. Choose **Set up two-factor** in the user menu.
2. Scan the code with your authenticator app. If you can't scan it, enter the key shown under it.
3. Enter the six-digit code the app shows and press **Turn on two-factor authentication**.
4. Save the ten recovery codes in your password manager. Each one signs you in once if you lose your device, and they are not shown again.

When two-factor becomes required for everyone, a banner at the top of each page shows the date.
```

After:

```
1. **Set up two-factor** is available in the user menu.
2. Save the ten recovery codes in your password manager. Each one signs you in once if you lose your device, and they are not shown again.
```

Token form, before:

```
- **Token name**: where the token is used.
- **Abilities**: tick **Read your team's sites, their health and history**. It is the only ability.
- **Expires at**: set a date no more than 90 days away. A token works for anyone who has a copy until it expires or you delete it. Left empty, it never expires.
```

After:

```
- **Token name**: a handy name, usually to remind you where the token is used.
- **Expires at**: set a date no more than 90 days away. Revoke sooner by deleting the key.
```

The same edit also removed a section on the name, email, and password fields, a five-item list of what a connected assistant can read, and a separate section on deleting and replacing tokens.

## Checklist

- [ ] The repo's structure and conventions were read before writing.
- [ ] Every doc the change affects is updated in the same change.
- [ ] Old names and values are gone from every doc.
- [ ] Nothing contradicts an accepted ADR without a superseding one proposed.
- [ ] Each section of a user guide covers something the reader may not have done yet.
- [ ] No section of a user guide repeats what the screen shows or walks the reader through.
- [ ] The text passes the `writing-plainly` checks.
