---
name: writing-plainly
description: "Use whenever you write or edit prose that people will read: documentation, READMEs, ADRs, user guides, changelogs, release notes, PR descriptions, commit messages, UI copy, emails, or any other generated text. Removes the habits that make agent-written text need a human editing pass: em dashes, persuasion, coaching, signposting, and stock phrases. Do not use for code, identifiers, or text quoted verbatim from another source."
metadata:
  author: alwayscurious
---
# Writing plainly

The rules every other writing skill in this set builds on. They come from
human editing passes on agent-written text: each rule is an edit a person kept
making by hand. Apply them as you write, then check the result before you
finish, so nobody has to make those edits again.

## Say what is there

Keep a sentence only if it tells the reader something they act on or need to
know. Cut sentences whose job is to persuade, reassure, coach, or justify.

| Kind | Removed |
|---|---|
| Value statement | "A complete profile is a profile that sells." |
| Reassurance | "We're on it. These numbers grow as we add coverage." |
| Coaching | Whole sections such as *Sanity checks after changing rules* or *Why this happens, and the real fix* |
| Hand-off | "Flag it to the team." |
| Justification | "Nothing downloads immediately because the export is processed in the background, so…" |
| Signposting | "Here's what each one does." / "Inside you'll find:" |
| Recommendation | "By email (recommended)" |

Keep what the reader will run into: a limit, a refusal, a condition, or what
happens next.

## Voice

- **No em dashes.** Use a period, colon, comma, or parentheses. This includes
  an en dash or a double hyphen standing in for one (` – `, ` -- `).
- **No italics for emphasis.** `*not*` becomes `not`.
- **No invented examples.** Don't make up sample records, names, quotes, or
  numbers. Describe what the thing does, or use a real example from the
  source.
- **Shorter is better.** "Lists suppliers for each product" beats "The
  sources products can be bought from. Supplier offers are both…".
- **Plain words.** Use the word the reader uses. Don't swap a common word for
  an impressive one.

## Phrases to cut

Search any text you add or edit for each of these, then rewrite or delete the
sentence.

| Cut | Example | Rewrite |
|---|---|---|
| Em dash (`—`), anywhere | "- **Edit** — the customer form: name, status…" | "- **Edit**: the customer form…" None in new or edited text. |
| "That's how / why / where / the…" | "That's the moment a trial becomes a customer; there is no separate step to remember." | Delete. If it carries a fact, state the fact. |
| "This is how / where / the…" | "**Catalog → Products.** This is where the products customers see are managed." | "**Catalog → Products.** The products customers see." |
| "No need to…" | "Members are managed from the detail page, no need to open the form." | "Manage members from the detail page." |
| "just" | "if you just want to stop paying, use **Cancel subscription**." | "To stop paying, use **Cancel subscription**." |
| "simply" | "By default a member simply follows their role" | "By default a member follows their role" |
| "deliberately", "by design" | "There is deliberately **no hard delete**" | "There is **no hard delete**" |
| "the fast way to", "the definitive…" | "This is the fast way to copy last month's prices." | Delete. |
| "on the spot", "straight to", "so you don't have to" | "a **+** to create the record on the spot, so you don't have to leave the form" | "a **+** that creates the record from the form" |
| "X, not Y" and "rather than" used to justify | "Editing a rule costs one recalculation, not one per save." | Delete. |
| "Worth knowing:" and similar lead-ins | "Worth knowing:" above a list | Drop the lead-in and keep the list. |
| Setup, colon, reveal | "The edits mostly added one kind of sentence: how to reach…" | "Most added sentences say how to reach…" |

Keep a "not" when the reader would otherwise do the wrong thing: "saving
recalculates every price, not only the one on screen" stays.

## Before you remove a sentence

- **Keep "never" and "always".** A sentence stating that something never or
  always happens is a guarantee, even if it reads as explanation. Don't cut or
  narrow it.
- **Keep refusals and limits** the reader will hit.
- **Keep the fact inside a cut phrase.** When a sentence is mostly filler
  around one fact, state the fact and delete the rest.

## What not to touch

- Code blocks, inline code, identifiers, URLs, and file paths.
- Quoted text, such as an error message, a label copied from a screen, or a
  quotation from a source.
- Text the user wrote and didn't ask you to edit.

## Check before you finish

1. Search the text you added or edited for `—`, ` – `, and ` -- `. Rewrite
   every hit outside code and quotes. From a shell:
   `grep -n -e '—' -e ' – ' -e ' -- ' FILE`.
2. Search for each phrase in Phrases to cut.
3. Read each sentence once more and ask whether the reader would miss it. If
   not, delete it.
