# Changelog

All notable changes to `alwayscurious/writeme` are documented here. This project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html) and the format of
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- Model-invoked skills: `writing-plainly` (rules for all prose people read, including no em dashes), `writing-repo-docs` (reading a repo's doc structure and keeping docs current), `writing-adrs` (reading, writing, and superseding ADRs), and `writing-user-guides` (in-app end-user guides in `docs/guide-*/`).
- User-invoked skills: `/strip-em-dashes`, `/edit-prose`, `/write-doc`, `/write-adr`, `/setup-docs`, `/update-docs`, and `/audit-docs`.
- Claude Code plugin and marketplace manifests in `.claude-plugin/`.
- Grok Build install instructions, through the Claude Code plugin or skills.sh.
- Boost guideline pointing agents at the model-invoked skills and making the doc update part of done.

### Changed

- Renamed the `writing-docs` skill to `writing-repo-docs`, so it no longer reads as the rules behind `/write-doc`. If `/setup-docs` already wrote "Activate the `writing-docs` skill" into your `CLAUDE.md` or `AGENTS.md`, run `/setup-docs` again or change the name by hand.