# Changelog

All notable changes to writeme are documented here. This project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html) and the format of
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- Model-invoked skills: `writing-plainly` (rules for all prose people read, including no em dashes), `writing-repo-docs` (reading a repo's doc structure and keeping docs current), and `writing-adrs` (reading, writing, and superseding ADRs).
- User-invoked skills: `/strip-em-dashes`, `/edit-prose`, `/write-doc`, `/write-adr`, `/setup-docs`, `/update-docs`, and `/audit-docs`.
- Claude Code plugin and marketplace manifests in `.claude-plugin/`.
- Grok Build install instructions, through the Claude Code plugin or skills.sh.
- Rules for text on a screen in `writing-plainly`: one short sentence per description, nothing the controls already show, no safeguards the system enforces, and values that hold in every environment. `/edit-prose` applies them to UI text in source files, and `/audit-docs` checks stated limits and timings against the code.
- Rules for user guides to a screen in `writing-repo-docs`: cover what the screen doesn't tell the reader, and cut steps they already took, steps the screen walks them through, and fields whose labels explain themselves.

### Changed

- Renamed the `writing-docs` skill to `writing-repo-docs`, so it no longer reads as the rules behind `/write-doc`. If `/setup-docs` already wrote "Activate the `writing-docs` skill" into your `CLAUDE.md` or `AGENTS.md`, run `/setup-docs` again or change the name by hand.