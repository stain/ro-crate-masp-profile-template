# Developing a profile with this template

How to start a profile from this template, build and check it, work with
branches and pull requests, publish it on GitHub Pages and release a
version. Parts of the template are still to be built (see the
[template's plan](https://github.com/stain/ro-crate-masp-profile-template/blob/main/template-dev/PLAN.md)): steps that depend on them are marked *planned*.

## Starting a new profile

1. On GitHub, mark this repository as a template once: *Settings → General →
   Template repository*.
2. For a new profile, choose *Use this template → Create a new repository*
   on the repository's front page. The new repository starts with one
   commit and no history from the template.
3. In the new repository, replace the template's placeholders:
   - `mkdocs.yml`: `site_name`, `site_description`, `repo_url`, and the
     Signposting links under `extra.signposting` (the example in the comments
     shows which).
   - `README.md`: replace it with `template-dev/README-profile.md` and fill
     in its `TODO:`s (what the profile is for, links, licence).
   - `LICENSE`: the profile's licence. The template is CC0 1.0, but a
     profile chooses its own; Apache-2.0 is suggested, with the text in
     `LICENSES/Apache-2.0.txt`. Keep `NOTICE` and `LICENSES/`: the files
     listed there keep their own licences.
   - `docs/index.md`: the specification.
   - `masp/profile-text.md`: the name and version in the first heading of
     the rules page.
   - Delete `template-dev/`, which is only for maintaining the template.
     `AGENTS.md` uses it to tell that the profile is not set up yet.
4. Enable GitHub Pages (see [Publishing on GitHub Pages](#publishing-on-github-pages)).
   An agent cannot do this for you.
5. If you use GitHub Copilot's cloud agent, let it reach the hosts the
   validators and the site build need. Its firewall allows package registries
   (npm, PyPI) by default, but not these. Under *Settings → Copilot →
   Internet access → Copilot in the cloud → Custom allowlist*, add a rule for
   each, then *Save changes*:
   - `w3id.org` and `www.researchobject.org`: the RO-Crate JSON-LD context;
   - `unpkg.com`: the diagram library that mkdocs' mermaid plugin loads.

   `.github/workflows/copilot-setup-steps.yml` installs the tools before the
   firewall starts, so they need nothing else. An agent cannot change these
   settings for you.

With GitHub Copilot, the *setup-profile* agent
(`.github/agents/setup-profile.agent.md`) does step 3 and reminds you of steps 4 and 5,
and adds a minimal "hello world" draft to build on: one requirement on the
root data entity, a Profile Crate with its MASP rules, generated SHACL, a
valid example and an invalid fixture, all validated. On GitHub, open the new
repository's *Agents* tab, choose *setup-profile* in the agent dropdown, and
give the profile's name, purpose, authors and licence. In the Copilot CLI use
`/agent`; in VS Code, choose the agent in Copilot Chat.

*Planned* (template plan, phase 6): a setup script or copier template that fills in
the names, IRIs, licence and authors in one step.

## Working with a coding agent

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

### Giving the agent tasks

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

- *Read AGENTS.md and DEVELOPMENT.md, then tell me how this repository is
  set up and what I need to decide to start my profile.*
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

## Repository layout

| Path | What |
|---|---|
| `docs/index.md` | The specification |
| `docs/profile/ro-crate-metadata.json` | The Profile Crate with the MASP rules: the source of the rules |
| `docs/profile/shacl/<token>/<version>/` | SHACL generated from the MASP rules with `scripts/masp_to_shacl.py`; committed |
| `docs/examples/<name>/` | Example RO-Crates that follow the profile, published on the site |
| `tests/fixtures/<name>/` | Invalid RO-Crates, each breaking one requirement; not published |
| `mkdocs.yml`, `overrides/main.html` | Site configuration and the FAIR Signposting `<link>`s in each page's `<head>` |
| `masp/profile-text.md` | Template of the rules page generated from the Profile Crate's MASP rules |
| `scripts/` | `masp_to_shacl.py` (SHACL from MASP rules) and `fix_xlsx_sync.py` (spreadsheet sync) |
| `package.json`, `package-lock.json` | Pinned npm tools: `masp-validate`, `generate-masp-docs`, `rochtml`, `markdownlint-cli2` |
| `requirements.txt` | Python packages: mkdocs and rocrate-validator |
| `.markdownlint-cli2.jsonc` | Which Markdown files are checked, and how |
| `.github/workflows/pages.yml` | Checks, builds and deploys the site |
| `.github/workflows/copilot-setup-steps.yml` | Installs the tools for GitHub Copilot's cloud agent before it starts |
| `AGENTS.md` | Instructions for coding agents (`CLAUDE.md` imports it) |
| `.github/agents/` | Custom Copilot agents for common tasks, such as `setup-profile` |
| `template-dev/` | Only for maintaining the template; deleted when a profile is set up |
| `.agents/skills/` | RO-Crate skills for coding agents, pinned; updated with `gh skill install`, see [The RO-Crate skills](#the-ro-crate-skills) |

`<token>` is a short name for the profile, such as `note-taking`, and
`<version>` its version: rocrate-validator knows the profile as
`<token>-<version>`, and requires the version to match the one in the profile
IRI.

Generated files (the site, rules pages, RO-Crate previews, SHACL) are not
edited by hand: change their source and regenerate.

## Building and checking locally

Requirements: Python 3.12 and Node.js 22. Install the pinned tools once:

```sh
npm ci
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/mkdocs serve            # preview on http://127.0.0.1:8000/
```

(On Windows, use `.venv\Scripts\` instead of `.venv/bin/`.)

Before pushing, run the checks:

```sh
npx --no-install markdownlint-cli2
.venv/bin/mkdocs build --strict

# regenerate the SHACL after changing the MASP rules; there should be no diff
.venv/bin/python scripts/masp_to_shacl.py docs/profile/ro-crate-metadata.json \
  docs/profile/shacl --token <token> --version <version>

# each example must pass, each fixture must fail
npx --no-install masp-validate docs/examples/<name>/ro-crate-metadata.json \
  docs/profile/ro-crate-metadata.json
.venv/bin/rocrate-validator validate --no-paging \
  --extra-profiles-path docs/profile/shacl -p <token>-<version> docs/examples/<name>
```

`--strict` turns warnings, such as a link to a page that does not exist,
into errors. rocrate-validator also runs the RO-Crate 1.3 checks, because the
generated SHACL profile declares itself a profile of RO-Crate 1.3.
`masp-validate` reports class counts only: an entity that breaks a property
rule is not counted, so the error may name the entity that should reference
it (for a note without an author: the metadata descriptor), while
rocrate-validator names the property.

Both validators download the RO-Crate 1.3 JSON-LD context from `w3id.org`.
Without network access, `masp-validate` silently uses an empty context and
reports confusing failures.

The workflow also generates the rules page of each Profile Crate with
`generate-masp-docs` and an RO-Crate preview of each `ro-crate-metadata.json`
with `rochtml`; see `.github/workflows/pages.yml`. Until a Profile Crate
exists in `docs/profile/`, the rules step only warns.

*Planned* (template plan, phase 3): a single build script that runs every
check, and runs in CI, so that local runs and CI do the same.

## Branches, pull requests and pushing

Clone with SSH, work on a branch, and merge into `main` through a pull
request:

```sh
git clone git@github.com:<owner>/<repository>.git
git switch -c <topic>
# edit, build, check, commit
git push -u origin <topic>
```

Then open a pull request on GitHub. The workflow runs on every pull request
to `main`: it checks the Markdown, builds the site and uploads it as the
`documentation-preview` artifact (kept for 3 days), which you can download
from the run's summary page to look at the result. It does not deploy.

Every push to `main` builds and deploys the site. To keep `main` deployable,
protect it under *Settings → Rules → Rulesets*: require a pull request and
the `build` status check.

## Publishing on GitHub Pages

Once per repository:

1. *Settings → Pages → Build and deployment → Source*: choose
   **GitHub Actions**.
2. Rerun the latest workflow run on `main` (*Actions →* the run *→ Re-run
   all jobs*), or push to `main`.

The site is then at `https://<owner>.github.io/<repository>/`; set it as
`site_url` in `mkdocs.yml` so that page links and the sitemap use it. GitHub
creates the `github-pages` environment the first time; by default it only
accepts deployments from the default branch, so pull requests and other
branches cannot deploy.

GitHub Pages cannot send HTTP `Link` headers, which is why the Signposting
links are written into each page's `<head>`. A custom domain is set under
*Settings → Pages → Custom domain*; for permanent identifiers use w3id
instead (see below).

## Releasing a version

The workflow publishes only the development version, from `main`, at the
root of the site. Serving each released version at its own path, from its git
tag, is *planned* (template plan, phase 4); until then a release is a tagged commit
with a DOI, and the site shows the latest `main`.

Before the first release:

- Turn on the repository at Zenodo: log in at <https://zenodo.org/> with
  GitHub, open *Account → GitHub*, and flip the switch for the repository.
  Each GitHub release then becomes a new version of one Zenodo record with
  its own DOI. Zenodo takes the record's metadata from `CITATION.cff` (or
  `.zenodo.json`) in the tagged commit; *planned*: add `CITATION.cff`.
- *Planned*: register the profile's w3id namespace with a pull request to
  [perma-id/w3id.org](https://github.com/perma-id/w3id.org), redirecting
  `https://w3id.org/<profile>/<version>` to the version's page.

For each release:

1. In a pull request, set the version and release date everywhere they
   appear: the Profile Crate (`version`, `datePublished`,
   `creativeWorkStatus`), the specification page, `CITATION.cff`, and the
   SHACL folder (`shacl/<token>/<version>/`, which rocrate-validator requires
   to match the profile IRI). Add a changelog entry. Run the checks.
2. Merge it, then tag the merge commit on `main` with the version, and push
   the tag:

   ```sh
   git switch main && git pull
   git tag -a <version> -m "<profile name> <version>"
   git push origin <version>
   ```

3. On GitHub, *Releases → Draft a new release*, choose the tag, and publish
   it. Zenodo mints the version DOI within a few minutes.
4. Add the DOI where readers need it: the README and, in the next version's
   pull request, the Profile Crate. A release cannot contain its own
   GitHub-minted DOI; the Zenodo *concept* DOI, which always resolves to the
   latest version, can be added after the first release. To have the DOI in
   the released files, upload the release to Zenodo by hand instead of
   through the GitHub integration, reserving the DOI on Zenodo's upload form
   before writing it into the files.
5. Start the next version on `main`: a new version number with a
   pre-release marker, and `creativeWorkStatus` back to draft.

A released version never changes. Fixes go into a new version, and terms
are never removed or redefined: deprecate them instead (see the template
plan's [Terms outside the versioned profiles](https://github.com/stain/ro-crate-masp-profile-template/blob/main/template-dev/PLAN.md#terms-outside-the-versioned-profiles)).
