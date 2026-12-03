# Agent card

Instructions for coding agents working in this repository. Read this first,
then [PLAN.md](PLAN.md), which says what has been decided and what to do next.
[DEVELOPMENT.md](DEVELOPMENT.md) has the build, branch, publishing and release
steps; keep it in step when they change.

## What this repository is

A template for writing RO-Crate profiles: a Markdown specification built with
mkdocs, and a Profile Crate whose MASP rules are the single source for SHACL
shapes, rules pages and validation. The build setup is copied from Five
Safes RO-Crate, but there is no profile yet: follow the phases in PLAN.md, and
record each decision in its Decisions section.

## Skills to load

The skills of [ro-crate-skills](https://github.com/stain/ro-crate-skills) are
in `.agents/skills/`, release v0.3.2 (Claude Code: install the plugin
instead). Never edit them there; update them with the `gh skill install`
command in the README. Load them by task, before acting:

| Task | Skill |
|---|---|
| Profile Crates, `conformsTo`, profile IRIs, `isProfileOf` | `ro-crate-profiles` |
| MASP rules, `masp-validate`, `masp_to_shacl.py`, `generate-masp-docs` | `ro-crate-masp` |
| Writing or editing `ro-crate-metadata.json` (examples, fixtures) | `ro-crate-create` |
| Checking crates, reading validator output | `ro-crate-validator` |
| What the RO-Crate specification requires or allows | `ro-crate-spec` |
| Differences between RO-Crate 1.2 and 1.3 | `ro-crate-compatibility` |
| Choosing tools, previews (`rochtml`), editors | `ro-crate-tools` |
| Releases, DOIs, Zenodo deposits, Signposting | `ro-crate-publish`, `ro-crate-deposit` |
| Fetching another crate or profile by its IRI | `ro-crate-retrieve` |
| Workflow or run crates (examples about workflows) | `ro-crate-workflows` |

Without skills, read the RO-Crate 1.3 specification and the
[MASP profile documentation](https://github.com/Language-Research-Technology/ro-crate-masp)
before changing rules.

## Ground rules

- The Profile Crate's MASP rules are the source. Never edit generated files
  (SHACL, rules pages, previews, spreadsheets) by hand: change the rules and
  regenerate.
- After changing a Profile Crate or an example, run the checks (once they
  exist, the build script in PLAN.md phase 3): `masp-validate` for each example
  and fixture, rocrate-validator with `ro-crate-1.3` and the profile's SHACL,
  and markdownlint. Report failures as they are.
- Terms are version-less and never change meaning; deprecate, do not remove.
- Check external facts before writing them: DOIs, standard versions, schema
  `$id`s, licences, vocabulary terms. Do not invent identifiers, authors,
  licences or versions; ask, or leave a clearly marked `TODO:`.
- Pin tool versions; the MASP tools are prototypes (npm 0.1.0).
- Licences: the template is CC0 1.0, except the files listed in `NOTICE`,
  which keep their own licences (keep their SPDX headers). Content written for a profile
  (specification, Profile Crate, terms, examples) takes the profile's licence,
  Apache-2.0 unless its authors chose another; do not copy text from
  elsewhere into the template without checking it can be CC0.
- `scripts/masp_to_shacl.py` is vendored from ro-crate-skills: fix bugs there
  too, and keep the commit noted in its header.
