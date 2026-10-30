---
name: audit-docs
description: "Audit a repository's docs for agent-writing habits (em dashes, stock phrases, coaching), broken links, stale names, and ADR index drift, and report or fix what it finds. Use only when the user explicitly invokes audit-docs."
disable-model-invocation: true
metadata:
  author: alwayscurious
---
# Audit docs

Check all existing docs against all rules in a full sweep. Apply `writing-repo-docs` and `writing-plainly`. If invoked in a context including user guide folders in a Laravel app, also apply `writing-user-guides`. For ADR folders, also apply `writing-adrs`.

Type: technical

## Target

Use the folder or files the user named after the command, or the whole doc tree if they named none. If the user said "fix", "implement changes", or "apply changes", edit files in place. Otherwise, report only.

## Checks

1. **Writing.** Every em dash, phrase from Phrases to cut, and italics used for emphasis, outside code and quotes. Search with grep, then read each hit in context.
2. **Links.** Every relative link and anchor points at a file and heading that exist.
3. **Names.** Commands, options, config keys, and labels in the docs still exist in the code. Grep the code to confirm anything in doubt. 
4. **ADRs.** Check that the index lists every ADR, numbers have no duplicates, and that each superseded ADR links to an ADR that exists.
5. **User guides** (if any). Each `README.md` contents list matches the chapter files and their order (with correct links).

## Report

Group findings by file, with line numbers, most serious first: broken links and stale names, then ADR drift, then writing. Give counts per check at the top. When fixing, say what you changed and explicitly list what you left for the user.
