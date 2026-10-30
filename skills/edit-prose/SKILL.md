---
name: edit-prose
description: "Make the editing pass a person would otherwise make on agent-written text: em dashes, stock phrases, persuasion, coaching, and filler, in the files or text the user names. Use only when the user explicitly invokes edit-prose."
disable-model-invocation: true
metadata:
  author: alwayscurious
---
# Edit prose

Make the edits a human editor would make on generated text, so they don't have to. Apply every rule in `writing-plainly`. If the text is a user guide in a Laravel app, also apply `writing-user-guides`. If it is an ADR, also apply `writing-adrs`.

Type: general

## Target

Use what the user named after the command: files, a folder, a glob, or text pasted into the message. If they named nothing, use the markdown and text files changed in the working tree. If that is empty too, ask.

For pasted text, reply with the edited text. For files, edit them in place.

## Steps

1. **Read the whole target** before changing anything, so you know what each sentence is for.
2. **Cut** each sentence that fails Say what is there in `writing-plainly`. Check Before you remove a sentence first.
3. **Rewrite** each hit from Phrases to cut and each em dash.
4. **Tighten** what's left: shorter sentences, plain words, no italics for emphasis.
5. **Keep the meaning.** Don't add facts, examples, or claims. Don't change code, quotes, identifiers, or labels.
6. **Check** with Check before you finish in `writing-plainly`.

## Report

For files, list each one with a line on what changed (for example "removed 4 em dashes, cut 2 coaching sentences"). Note any sentence you kept that a rule would cut, and why. For pasted text, put that note under the edited text.
