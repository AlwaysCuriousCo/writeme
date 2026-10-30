# writeme

Skills that stop coding agents from writing prose someone has to fix. Install them in Claude Code, Claude Cowork, Codex, Grok Build, or a Laravel app, and the agent writes docs, READMEs, ADRs, commit messages, and UI copy without the em dashes, stock phrases, and coaching you would otherwise edit out by hand. The same skills keep your docs and ADRs in step with the code.

Every rule comes from an edit a person kept making on agent-written text.

## What it fixes

Left alone, coding agents:

- add em dashes, "simply", "just", and "This is where…" openers
- write sentences that persuade, reassure, or coach the reader instead of stating what is there
- append a paragraph for each change instead of fixing the sentence that is now wrong
- let docs and ADRs drift from the code they describe

With the skills installed, the agent makes these edits itself:

| Agent wrote | Agent writes |
|---|---|
| - **Edit** — the customer form: name, status… | - **Edit**: the customer form… |
| **Catalog → Products.** This is where the products customers see are managed. | **Catalog → Products.** The products customers see. |
| Members are managed from the detail page, no need to open the form. | Manage members from the detail page. |
| This is the fast way to copy last month's prices. | *(deleted)* |

## What's included

Eleven skills in two kinds, following the split in [Matt Pocock's skills](https://github.com/mattpocock/skills):

- **Model-invoked** skills hold the rules. The agent loads one when the task fits, such as writing a doc, changing a feature whose docs must change, or touching something an ADR covers.
- **User-invoked** skills run only when you call them. Each runs one task using the rules.

### Model-invoked

| Skill | Covers |
|---|---|
| [writing-plainly](skills/writing-plainly/SKILL.md) | All prose people read: no em dashes, no stock phrases, no persuasion or coaching, no invented examples. Every other skill builds on it. |
| [writing-repo-docs](skills/writing-repo-docs/SKILL.md) | Reads the repo's doc structure, picks the document a change belongs in, and treats the doc update as part of done. |
| [writing-adrs](skills/writing-adrs/SKILL.md) | Finds the repo's ADRs, checks changes against accepted decisions, and writes or supersedes ADRs. |
| [writing-user-guides](skills/writing-user-guides/SKILL.md) | In-app end-user guides in a Laravel app, using the labels users see on screen. |

### User-invoked

| Command | Does |
|---|---|
| [edit-prose](skills/edit-prose/SKILL.md) | The full editing pass: em dashes, stock phrases, persuasion, coaching, filler. |
| [strip-em-dashes](skills/strip-em-dashes/SKILL.md) | Rewrites every em dash out of the files or text you name, and changes nothing else. |
| [write-doc](skills/write-doc/SKILL.md) | Drafts a new document from a short interview. |
| [write-adr](skills/write-adr/SKILL.md) | Records a decision as a new ADR, or supersedes one. |
| [setup-docs](skills/setup-docs/SKILL.md) | Maps the repo's docs, ADRs, and guides into `CLAUDE.md` or `AGENTS.md`. Run once per repo. |
| [update-docs](skills/update-docs/SKILL.md) | Updates every doc the current branch's code changes affect. |
| [audit-docs](skills/audit-docs/SKILL.md) | Reports or fixes writing habits, broken links, stale names, and ADR index drift. |

## Install

Use one route per agent. Installing through two routes gives the agent two copies of each skill.

### Claude Code

```
/plugin marketplace add AlwaysCuriousCo/writeme
/plugin install writeme@alwayscurious
```

Or from a shell:

```bash
claude plugin marketplace add AlwaysCuriousCo/writeme
claude plugin install writeme@alwayscurious
```

### Claude Cowork and Claude in Chrome

In the Claude desktop app, open **Customize → Plugins → Browse plugins**, add the marketplace `AlwaysCuriousCo/writeme`, and install **writeme**. Claude in Chrome uses the same plugins when its side panel runs as a Cowork session.

### Codex

```bash
codex plugin marketplace add AlwaysCuriousCo/writeme
```

Then enter `/plugins` in Codex, open the Always Curious marketplace, and install **writeme**. Start a new session to load the skills.

### Grok Build

Grok Build reads Claude Code plugins, so if writeme is installed in Claude Code, Grok already has the skills. Otherwise, install them with [skills.sh](https://skills.sh):

```bash
npx skills@latest add AlwaysCuriousCo/writeme -a grok
```

This copies the skills into the project's `.grok/skills/`. Add `-g` to copy them into `~/.grok/skills/` for every project instead. Run `npx skills@latest update` to refresh them.

### Laravel, with Laravel Boost

```bash
composer require --dev alwayscurious/writeme
php artisan boost:update
```

Boost adds the package's guideline to the app's `CLAUDE.md` or `AGENTS.md` and copies the skills into each agent's skills folder. It only reads direct dependencies, so require the package in the app itself. Tested with Laravel Boost 2.10.

To leave a skill out, add it to `skills.exclude` in `config/boost.php`:

```php
'skills' => [
    'exclude' => ['writing-user-guides'],
],
```

To update, run `composer update alwayscurious/writeme` and `php artisan boost:update`.

### Other agents

For an agent that supports [skills.sh](https://skills.sh):

```bash
npx skills@latest add AlwaysCuriousCo/writeme
```

The installer asks which skills and which agent to use. Run `npx skills@latest update` to refresh them.

Any agent that reads `SKILL.md` folders can also use a copy. Copy the folders you want from `skills/` into the agent's skills folder, and include `writing-plainly`, since the others build on it. Claude.ai takes skill uploads one at a time under **Customize → Skills**. Copies don't update themselves.

## Use

Run `setup-docs` once in each repo where you want docs kept current. It records where the repo keeps its docs, ADRs, and guides so the agent finds them every session. A Laravel app with Boost doesn't need it.

Call a user-invoked skill by name:

| Agent | Syntax |
|---|---|
| Claude Code, Claude Cowork | `/edit-prose`, or `/writeme:edit-prose` when installed as a plugin |
| Codex | `$edit-prose` |
| Grok Build | `/edit-prose` |
| ChatGPT | `@edit-prose` |

Name the files, a folder, or paste the text after the command. With no target, `edit-prose` and `strip-em-dashes` work on the markdown and text files changed in the working tree.

## Conventions

`writing-repo-docs` and `writing-adrs` follow the structure the repo already has. With none, they use `docs/` for developer docs and `docs/adr/` for ADRs, with the Nygard sections.

`writing-user-guides` looks for guides in `docs/guide-{audience}/`, one folder per audience (for example `docs/guide-admin/` and `docs/guide-app/`), each with a `README.md` contents list. To keep guides elsewhere, name the folders in your `CLAUDE.md` or `AGENTS.md`. It has specific guidance for [Filament](https://filamentphp.com), [Livewire](https://livewire.laravel.com), and [Inertia](https://inertiajs.com), and works without them.

## Requirements

- Claude Code, Claude Cowork, Codex, Grok Build, or another agent that reads skills.
- For Boost: PHP 8.3+, a Laravel app, and [Laravel Boost](https://github.com/laravel/boost) 2.4+.

## Contributing

These rules come from our own real editing passes. To help us improve writeme, open an issue with a text comparison of agentic output next to your own editing passes and we'll see if it can be wrapped up into the skills. 

```
.agents/plugins/marketplace.json # Codex marketplace
.claude-plugin/
├── marketplace.json             # Claude marketplace
└── plugin.json                  # lists every skill folder
.codex-plugin/plugin.json        # Codex plugin manifest
scripts/build-openai-plugin.py   # builds the ChatGPT plugin archive
assets/plugin-icon.svg           # listing icon
guidelines/core.md               # loaded in every Boost app
skills/
├── writing-plainly/             # model-invoked
├── writing-repo-docs/
├── writing-adrs/
├── writing-user-guides/
├── edit-prose/                  # user-invoked
├── strip-em-dashes/
├── write-doc/
├── write-adr/
├── setup-docs/
├── update-docs/
└── audit-docs/
```

To add a skill:

1. Create its folder in `skills/`.
2. Add its path to `.claude-plugin/plugin.json`.
3. Add a row to the matching table in this README.
4. For a user-invoked skill, set `disable-model-invocation: true` in `SKILL.md` and `policy.allow_implicit_invocation: false` in `agents/openai.yaml`. A user-invoked skill may apply model-invoked skills, never another user-invoked one.

When releasing, keep the version the same in `.claude-plugin/plugin.json` and `.codex-plugin/plugin.json`. `python3 scripts/build-openai-plugin.py` checks this and writes the ChatGPT archive to `dist/`.

## Credits

The model-invoked and user-invoked split comes from [Matt Pocock's skills](https://github.com/mattpocock/skills).

## License

MIT. See [LICENSE.md](LICENSE.md).
