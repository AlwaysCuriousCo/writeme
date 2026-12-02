---
name: writing-plainly
description: "Use whenever you write or edit prose that people will read: documentation, READMEs, ADRs, user guides, changelogs, release notes, PR descriptions, page content, commit messages, UI copy, emails, or any other generated text. Removes the habits that make agent-written text need a human editing pass: em dashes, persuasion, coaching, signposting, stock phrases, and UI text that repeats what the screen shows. Do not use for code, identifiers, or text quoted verbatim from another source."
metadata:
  author: alwayscurious
---
# Writing plainly

The rules every other writing skill in this set builds on. They come from human editing passes on agent-written text: each rule is an edit a person kept making by hand. Apply them as you write, then check the result before you finish, so nobody has to make those edits again.

Type: general

## Say what is there

Keep a sentence only if it tells the reader something they act on or need to know. Cut sentences whose job is to persuade, reassure, coach, or justify.

| Kind | Removed |
|---|---|
| Value statement | "A complete profile is a profile that gets results." |
| Reassurance | "We're on it. This list grows as we add integrations." |
| Coaching | Whole sections such as *Sanity checks after changing settings* or *Why this happens, and the real fix* |
| Hand-off | "Flag it to the team." |
| Justification | "Nothing downloads immediately because the export is processed in the background, so…" |
| Signposting | "Here's what each one does." / "Inside you'll find:" |
| Recommendation | "By email (recommended)" |

Cut first. Summarize only if the reader needs the information, and then in one short sentence.

## Voice

- **No em dashes.** Use a period, colon, comma, or parentheses. This includes an en dash or a double hyphen standing in for one (` – `, ` -- `).
- **No italics for emphasis.** `*not*` becomes `not`.
- **No invented examples.** Don't make up sample records, names, quotes, or numbers. Describe what the thing does, or use a real example from the source.
- **Shorter is better.** "Lists contacts for each account" beats "The people an account can be reached through. Contact entries are both…".
- **One idea per sentence.** Split a long sentence into short ones. A clause in parentheses gets its own sentence. "The certificate is validated over HTTP (or, with pre-validation on, by two TXT records)" becomes "The certificate is validated over HTTP. With pre-validation on, two TXT records validate it." Parentheses around a short value, such as a path or hostname, can stay.
- **Plain words.** Use the word the reader uses. Don't swap a common word for an impressive one.

## Phrases to cut

Search any text you add or edit for each of these, then rewrite or delete the sentence.

| Cut | Example | Rewrite |
|---|---|---|
| Em dash (`—`), anywhere | "- **Edit** — the customer form: name, status…" | "- **Edit**: the customer form…" None in new or edited text. |
| "That's how / why / where / the…" | "That's the moment a draft goes live; there is no separate step to remember." | Delete. If it carries a fact, state the fact. |
| "This is how / where / the…" | "**Settings → Templates.** This is where the templates your team uses are managed." | "**Settings → Templates.** The templates your team uses." |
| "No need to…" | "Members are managed from the detail page, no need to open the form." | "Manage members from the detail page." |
| "just" | "if you just want to stop paying, use **Cancel subscription**." | "To stop paying, use **Cancel subscription**." |
| "simply" | "By default a member simply follows their role" | "By default a member follows their role" |
| "deliberately", "by design" | "There is deliberately **no hard delete**" | "There is **no hard delete**" |
| "the fast way to", "the definitive…" | "This is the fast way to copy last month's report." | Delete. |
| "on the spot", "straight to", "so you don't have to" | "a **+** to create the record on the spot, so you don't have to leave the form" | "a **+** that creates the record from the form" |
| "X, not Y" and "rather than" used to justify | "Importing a file costs one sync, not one per row." | Delete. |
| "Worth knowing:" and similar lead-ins | "Worth knowing:" above a list | Drop the lead-in and keep the list. |
| Setup, colon, reveal | "The edits mostly added one kind of sentence: how to reach…" | "Most added sentences say how to reach…" |

Keep a "not" when the reader would otherwise do the wrong thing: "saving a template updates every document that uses it, not only the one on screen" stays.

## Before you remove a sentence

- **Keep the fact inside a cut phrase.** When a sentence is mostly filler around one fact, state the fact and delete the rest.
- **Keep the one consequence a person needs before acting**, if nothing else in the flow tells them. Shorten it: "Change a user's username. They are signed out and sign in with the new name." becomes "Change a user's username and sign them out."

## Text on a screen

Descriptions, helper text, card text, and dialog text in an app sit next to the controls they describe, so they say only what those controls don't. On a screen, these rules apply on top of the ones above.

| Cut | Before | After |
|---|---|---|
| Mechanics in a description: timings, restarts, limits, alerts, and when it applies | "Cache settings for this site. A change restarts the site within a minute. These settings apply only where a cache is available." | "Cache settings for this site." |
| What a field, label, or control next to it already shows | "Outgoing mail goes through the relay with its own login. The relay accepts only the sender domains below." | "Outgoing mail goes through the relay with its own login." |
| Helper text on a control that explains itself | A **Dry run** toggle with "Reports what would change without changing anything." | The toggle, with no helper text. |
| Safeguards the system enforces | "Commands that run arbitrary code or wait for input are refused. A command stops after two minutes." | Delete. Someone who runs a refused command finds out then. |
| An explanation where a fact will do | "The tunnel opens the database and closes on Ctrl-C or after 4 hours." | "Window: 4 hours" |
| A vendor name where the feature isn't tied to that vendor | "The zone's records, and Cloudflare's zone-wide controls when the zone is on Cloudflare." | "The zone's records and provider details." |
| One environment's name or value | "The token is in the sandbox's config file." | "The token is in `envs/<env>/config`." |

- **One short sentence per description.** Keep the sentence that says what the thing is. A panel whose fields say it all needs no description.
- **Hide a control that does nothing** instead of explaining when it works. If a section only applies where a cache exists, hide it everywhere else.
- **Take environment values from settings.** Hostnames, paths, and similar values come from the environment's configuration, so the text is right in every environment.
- **Name buttons and fields as the screen shows them.** If the button says **Check status**, don't call it "Check".

## What not to touch

- Code blocks, inline code, identifiers, URLs, and file paths.
- Quoted text, such as an error message, a label copied from a screen, or a quotation from a source.
- Text the user wrote and didn't ask you to edit.

## Check before you finish

1. Search the text you added or edited for `—`, ` – `, and ` -- `. Rewrite every hit outside code and quotes. From a shell: `grep -n -e '—' -e ' – ' -e ' -- ' FILE`.
2. Search for each phrase in Phrases to cut.
3. Check each name, number, limit, and timing you keep against the code. A stated "4 hours" must match the limit the code sets.
4. Read each sentence once more and ask whether the reader would miss it. If not, delete it.
