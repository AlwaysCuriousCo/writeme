---
name: write-adr
description: "Record an architecture decision as a new ADR, or supersede an existing one, from a short interview. Use only when the user explicitly invokes write-adr."
disable-model-invocation: true
metadata:
  author: alwayscurious
---
# Write an ADR

Record one decision. Apply `writing-adrs` and `writing-plainly`.

Type: technical

## 1. Read

Find the ADR folder, format, and next number as `writing-adrs` describes. Read every accepted ADR that touches the same area. If this decision replaces one, note which.

## 2. Ask

Ask only what the conversation and the code don't already answer, in one message:

- **The decision**, in one sentence.
- **Why now**: the problem or requirement that forces it.
- **Options considered**, and why each one lost.
- **Costs**: what gets harder or more expensive.
- **Status**: Proposed, or already Accepted.

## 3. Write

Write the ADR in the repo's format with the next free number. Use only what the user, the code, and the repo say. Mark anything still open as `TODO: …`.

If it supersedes an ADR, update the old one's status and link, and the folder's index, in the same change.

## 4. Check

Run the `writing-adrs` checklist. Tell the user the file path and list any `TODO` gaps.
