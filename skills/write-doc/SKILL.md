---
name: write-doc
description: "Draft a new document (README, how-to, reference page, developer doc, release notes, or a standalone piece of writing) from a short interview. Use only when the user explicitly invokes write-doc."
disable-model-invocation: true
metadata:
  author: alwayscurious
---
# Write a doc

Draft one document with the user. Apply `writing-plainly` throughout. In a repository, also apply `writing-repo-docs`. If the document is an ADR, stop and suggest `/write-adr`.

Type: general

## 1. Ask

Ask only what the user's message and the repo don't already answer, in one message:

- **What it is**: the kind of document and its subject.
- **Who reads it**, and what they will do after reading.
- **Where it goes**: a file path, or "reply here".
- **Sources**: code, files, notes, or links to work from.

## 2. Gather

Read the sources. In a repository, read its doc structure the way `writing-repo-docs` describes, and follow its conventions. Take commands, config, names, and output from the source, never from memory.

## 3. Draft

- Open with what the reader came for.
- Use headings only where the reader will scan for a section.
- Leave a marked gap (`TODO: …`) for anything the sources don't settle, rather than inventing it.

## 4. Check and hand over

Run Check before you finish from `writing-plainly`. Write the file, or reply with the text. List any `TODO` gaps for the user to fill.
