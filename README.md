# RO-Crate profile template

A template, in preparation, for writing [RO-Crate](https://www.researchobject.org/ro-crate/)
profiles as a Markdown specification together with a Profile Crate whose
[MASP](https://github.com/Language-Research-Technology/ro-crate-masp) rules
generate SHACL shapes for [rocrate-validator](https://github.com/crs4/rocrate-validator),
rules pages and previews, published with mkdocs on GitHub Pages.

It has the mkdocs setup and GitHub Actions workflow, but no profile yet: see
[PLAN.md](PLAN.md). [DEVELOPMENT.md](DEVELOPMENT.md) explains how to start a
profile, build and check it, publish it on GitHub Pages and release it.
Agents start with [AGENTS.md](AGENTS.md).

## Getting started with a coding agent

The repository is set up for coding agents such as GitHub Copilot, Claude
Code or OpenAI Codex. [AGENTS.md](AGENTS.md) is their instruction card: it
points them to the plan, the ground rules and the skills to load. Copilot
reads `AGENTS.md` itself, and Claude Code reads it through `CLAUDE.md`. If an
agent seems not to know the rules, start your prompt with *Read AGENTS.md
first.*

### The RO-Crate skills

The [RO-Crate Skills](https://github.com/stain/ro-crate-skills) teach the
agent RO-Crate, Profile Crates, MASP rules and the validators.

**GitHub Copilot, Codex and others: nothing to install.** The skills are
committed in `.agents/skills/`, pinned to release v0.3.2. GitHub Copilot reads
them there in its cloud agent on GitHub, the Copilot CLI and agent mode in
VS Code, and so do Codex, Cursor, Gemini CLI and other agents.

You only need the command below to **update** them to a newer release: the
pinned release is already in the repository, so there is nothing to install
to use it. Run it in the repository folder, on Windows, macOS or Linux, with
[GitHub CLI](https://cli.github.com/) 2.90.0 or later, logged in
(`gh auth login`; without it GitHub's API limit stops the install part way),
after changing `v0.3.2` to the new release, and update the release named in
`NOTICE` with it:

```sh
gh skill install stain/ro-crate-skills --all --pin v0.3.2 --dir .agents/skills --force
```

To see which release is the latest, and what changed in it:

```sh
gh release view --repo stain/ro-crate-skills
```

or look at <https://github.com/stain/ro-crate-skills/releases>. The skills
installed here record their release as `github-ref` in each `SKILL.md`'s
front matter. When updating, also update `scripts/masp_to_shacl.py` from the
same release (`skills/ro-crate-masp/scripts/` there).

**Claude Code** does not read `.agents/skills/`. Install the skills as a
plugin instead, once per user, by typing these commands in Claude Code:

```text
/plugin marketplace add stain/ro-crate-skills
/plugin install ro-crate-skills@ro-crate-skills
```

Then restart Claude Code. In claude.ai and the
Claude apps, add *RO-Crate Skills* under *Customize → Plugins* once it is
listed there.

**Copilot CLI, all your projects**: to have the skills outside this
repository too, install them as a plugin:

```sh
copilot plugin marketplace add stain/ro-crate-skills
copilot plugin install ro-crate-skills@ro-crate-skills
```

### Working with the agent

**On GitHub, in the browser.** Copilot's cloud agent works in GitHub's own
environment and answers with a pull request; nothing needs installing.

- Open the repository's *Agents* tab (or <https://github.com/copilot/agents>
  and choose this repository), type a task, such as one of the prompts
  below, and start it. Copilot works on a new branch and opens a draft pull
  request, which you can follow while it works.
- Or open an issue describing the task and assign it to Copilot.
- To ask for changes, comment on its pull request, mentioning `@copilot`.

The cloud agent reads `AGENTS.md` and the skills from the repository, so
they have to be committed on the branch it starts from. GitHub's
documentation lists skills for the cloud agent, but not for the plain
Copilot Chat on github.com: give tasks to the agent, not the chat.

**On your computer.** Start an agent in the repository folder: `copilot`
(Copilot CLI), Copilot Chat in *Agent* mode in VS Code, or `claude` (Claude
Code). It works on your checkout; you commit and push.

Either way, review the agent's changes as you would a colleague's pull
request: it should run the checks and report failures, and leave a `TODO:`
rather than invent identifiers, DOIs, licences or authors.

Example prompts, from getting oriented to releasing:

- *Read AGENTS.md and PLAN.md, then tell me where the template stands and
  what the next step is.*
- *Carry out the next step of PLAN.md phase 1. Ask me the open questions it
  needs before you change anything.*
- *This repository is now the profile for describing soil samples in
  RO-Crate. Follow "Starting a new profile" in DEVELOPMENT.md: the profile is
  called Soil Sample Crate, its authors are me and (ORCID ...), and its
  licence is Apache-2.0. Ask me for anything else.*
- *Draft the specification in docs/index.md: an overview, the intended use,
  and the requirements with MUST, SHOULD and MAY. Mark what you are unsure
  of with TODO.*
- *Add a requirement that every Person in the crate has an affiliation to an
  Organization, then regenerate the SHACL and the rules page.*
- *Which existing RO-Crate profiles could this profile build on with
  isProfileOf? Check that each one you suggest exists.*
- *Create a minimal example crate in docs/examples/minimal/ and an invalid
  fixture that breaks exactly one requirement, and validate both.*
- *Run all the checks and explain each failure.*
- *Prepare release 0.1.0 following DEVELOPMENT.md, in a branch. Do not tag
  or push.*

## Building the documentation

```sh
python -m pip install -r requirements.txt
python -m mkdocs serve
```

The GitHub Actions workflow, [`.github/workflows/pages.yml`](.github/workflows/pages.yml),
also checks the Markdown, generates the rules pages and RO-Crate previews, and
deploys the site to GitHub Pages from `main`.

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
