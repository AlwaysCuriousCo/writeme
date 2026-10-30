---
name: strip-em-dashes
description: "Rewrite every em dash out of the files or text the user names. Use only when the user explicitly invokes strip-em-dashes."
disable-model-invocation: true
metadata:
  author: alwayscurious
---
# Strip em dashes

Type: general

Remove em dashes from text without changing what it says. Apply the em dash rule and What not to touch from `writing-plainly`. Change nothing else.

## Target

Use what the user named after the command: files, a folder, a glob, or text pasted into the message. If they named nothing, use the markdown and text files changed in the working tree (`git diff --name-only` and untracked files). If that is empty too, ask.

## Steps

1. **Find every hit.** For files: `grep -rn -e '—' -e ' – ' -e ' -- ' TARGET`. Count the hits.
2. **Skip what isn't prose.** Leave code blocks, inline code, URLs, command-line flags (`--force`), quoted text, and number ranges with an en dash (`2019–2024`).
3. **Rewrite each sentence.** Pick the punctuation that keeps the meaning:

   | Em dash used for | Rewrite with |
   |---|---|
   | A label and its description (`**Edit** — the form`) | A colon: `**Edit**: the form` |
   | An aside in the middle of a sentence | Commas, or parentheses if it is incidental |
   | An explanation or list after a clause | A colon |
   | A second thought tacked on the end | A period and a new sentence |

   If the clause after the dash is filler, delete it instead.
4. **Fix only the dash.** Don't reword the rest of the sentence or apply other cuts.
5. **Check.** Run the search again to confirm that every remaining hit was one skipped by step 2.

## Report

Say how many dashes you removed in each file and number how many you left with a generic reason message (present in code, quote, or range). Provide a list of kept em-dashes ONLY if specified. 
