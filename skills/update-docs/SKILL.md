---
name: update-docs
description: "Bring the docs in line with the current branch: find what the code changes affect and update the README, developer docs, ADRs, user guides, and changelog to match. Use only when the user explicitly invokes update-docs."
disable-model-invocation: true
metadata:
  author: alwayscurious
---
# Update docs

Catch the docs up with code changes made without them. Apply `writing-repo-docs` and `writing-plainly`. Where a change touches a user guide in a Laravel app, also apply `writing-user-guides`. Where it touches an ADR, also apply `writing-adrs`.

Type: technical

## 1. Find the changes

Use what the user named after the command (a commit range, branch, or files). If they named nothing, compare the current branch with the default branch: `git diff $(git merge-base HEAD origin/HEAD)` plus uncommitted changes. If there is no remote, ask for the base.

## 2. List what users and developers will notice

From the diff, list each new, renamed, or removed command, option, config key, environment variable, route, screen, label, default, and behavior. Ignore refactors that change none of these.

## 3. Find the docs that cover each item

Read the repo's doc structure as `writing-repo-docs` describes. Grep the doc tree for every old name and value.

## 4. Update

Work through When you build or change a feature in `writing-repo-docs` for each item. If a change contradicts an accepted ADR, stop and ask the user before proposing a superseding one.

## 5. Check and report

Run the `writing-plainly` checks on every doc you edited. List each doc changed, with a line on why, and anything you left for the user to decide.
