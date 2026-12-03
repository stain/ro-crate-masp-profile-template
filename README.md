# RO-Crate profile template

A template, in preparation, for writing [RO-Crate](https://www.researchobject.org/ro-crate/)
profiles as a Markdown specification together with a Profile Crate whose
[MASP](https://github.com/Language-Research-Technology/ro-crate-masp) rules
generate SHACL shapes for [rocrate-validator](https://github.com/crs4/rocrate-validator),
rules pages and previews, published with mkdocs on GitHub Pages.

It has the mkdocs setup and GitHub Actions workflow, but no profile yet: see
[PLAN.md](PLAN.md). Agents start with [AGENTS.md](AGENTS.md).

## Building the documentation

```sh
python -m pip install -r requirements.txt
python -m mkdocs serve
```

The GitHub Actions workflow, [`.github/workflows/pages.yml`](.github/workflows/pages.yml),
also checks the Markdown, generates the rules pages and RO-Crate previews, and
deploys the site to GitHub Pages from `main`.

## Licence

This template, including its scripts, is dedicated to the public domain under
[CC0 1.0](LICENSE): profiles made from it may use any licence. For a profile's
specification and Profile Crate we suggest the
[Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0), as the
RO-Crate specification uses.

`scripts/masp_to_shacl.py` is copied from
[ro-crate-skills](https://github.com/stain/ro-crate-skills) and
`scripts/fix_xlsx_sync.py` from
[Five Safes RO-Crate](https://github.com/eScienceLab/Five-Safes-RO-Crate);
the copies here are CC0.
