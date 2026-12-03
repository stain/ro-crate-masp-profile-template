# RO-Crate MASP profile template

A template, in preparation, for writing [RO-Crate](https://www.researchobject.org/ro-crate/)
profiles as a Markdown specification together with a Profile Crate whose
[MASP](https://github.com/Language-Research-Technology/ro-crate-masp) rules
generate SHACL shapes for [rocrate-validator](https://github.com/crs4/rocrate-validator),
rules pages and previews, published with mkdocs on GitHub Pages. It comes
ready for coding agents, with instructions in [AGENTS.md](AGENTS.md) and the
[RO-Crate skills](https://github.com/stain/ro-crate-skills) committed in
`.agents/skills/`.

It has the mkdocs setup, the GitHub Actions workflow and the agent setup, but
no example profile yet: see [template-dev/PLAN.md](template-dev/PLAN.md) for
what is planned.

## Starting a profile

1. Choose *Use this template → Create a new repository* above.
2. Set it up, by hand or with an agent, following "Starting a new profile" in
   [DEVELOPMENT.md](DEVELOPMENT.md). With GitHub Copilot, you can give the
   task when creating the repository, in *Jumpstart your project with
   Copilot*, for example:

   ```text
   Set up this repository as a new RO-Crate profile with a minimal hello
   world draft, following AGENTS.md and .github/agents/setup-profile.agent.md.
   The profile is <name>, about <what crates following it describe>.
   Authors: <name>, <ORCID>. Licence: Apache-2.0.
   ```

   Or create the repository without a prompt, then choose the
   *setup-profile* agent in its *Agents* tab.
3. Enable GitHub Pages in the new repository (*Settings → Pages → Source:
   GitHub Actions*), and for Copilot allow the hosts the validators need
   (step 5 of "Starting a new profile" in DEVELOPMENT.md).

[DEVELOPMENT.md](DEVELOPMENT.md) also explains working with coding agents
(Copilot on GitHub or locally, Claude Code), building and checking, GitHub
Pages and releases. It stays in the new repository, while this README is
replaced by the profile's own.

## Licence

This template is dedicated to the public domain under [CC0 1.0](LICENSE),
apart from the files listed below: profiles made from it may use any licence. For a profile's
specification and Profile Crate we suggest the
[Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0), as the
RO-Crate specification uses.

These files keep the licences of their sources (see [NOTICE](NOTICE)):

- `scripts/masp_to_shacl.py` and the agent skills in `.agents/skills/`,
  copied from [ro-crate-skills](https://github.com/stain/ro-crate-skills):
  [Apache License 2.0](LICENSES/Apache-2.0.txt).
- `scripts/fix_xlsx_sync.py` and `docs/stylesheets/extra.css`, copied from
  [Five Safes RO-Crate](https://github.com/eScienceLab/Five-Safes-RO-Crate):
  [MIT License](LICENSES/MIT.txt).
