# Developing a profile with this template

How to start a profile from this template, build and check it, work with
branches and pull requests, publish it on GitHub Pages and release a
version. To change a profile without a coding agent, start with
[Making changes by hand](#making-changes-by-hand): it says which few files
you edit and what is generated from them. Parts of the template are still to be built (see the
[template's plan](https://github.com/stain/ro-crate-masp-profile-template/blob/main/template-dev/PLAN.md)): steps that depend on them are marked *planned*.

## Starting a new profile

1. On GitHub, mark this repository as a template once: *Settings → General →
   Template repository*.
2. For a new profile, choose *Use this template → Create a new repository*
   on the repository's front page. The new repository starts with one
   commit and no history from the template.
3. In the new repository, replace the template's placeholders. The quickest
   way is the **Set up profile** workflow (*Actions → Set up profile → Run
   workflow*, then fill in the form), or in a clone:

   ```sh
   python scripts/setup_profile.py --name "<name>" --description "<one sentence>" \
     --author "<name> https://orcid.org/<orcid>" [--license Apache-2.0] \
     [--base https://w3id.org/<profile>/] [--token <short-name>]
   ```

   Both do all of the following, then generate the Profile Crate; by hand:
   - `mkdocs.yml`: `site_name`, `site_description`, `repo_url`, and under
     `extra.profile` the `base` of the profile's IRIs (the w3id namespace, or
     until it is registered the GitHub Pages URL, ending in `/`) and a short
     `token` (see [Versions, terms and identifiers](#versions-terms-and-identifiers)).
   - `docs/index.md`: the landing page, with the profile's name and purpose.
   - `docs/dev/index.md`: the specification. Its front matter holds the
     profile's name, description, licence and authors (from which the
     Profile Crate is generated), the permalink and the Signposting links.
   - `docs/dev/entities/`: the hello world page `Root.md`, for the root
     dataset, to adapt (see [Describing entities](#describing-entities)), with the example in
     `docs/dev/examples/hello-world/` and the fixture in `tests/fixtures/`.
   - `docs/terms/index.md`: the terms page's heading (the term set's name),
     first paragraph and the licence in its front matter.
   - Then replace `https://example.org/TODO-profile/` everywhere with the
     base, and run `python scripts/profile_tool.py generate`.
   - `README.md`: replace it with `template-dev/README-profile.md` and fill
     in its `TODO:`s (what the profile is for, links, licence).
   - `LICENSE`: the profile's licence. The template is CC0 1.0, but a
     profile chooses its own; Apache-2.0 is suggested, with the text in
     `LICENSES/Apache-2.0.txt`. Keep `NOTICE` and `LICENSES/`: the files
     listed there keep their own licences.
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
repository's *Agents* tab, click the Copilot icon in the prompt box, choose
*setup-profile* in its menu, and
give the profile's name, purpose, authors and licence. In the Copilot CLI use
`/agent`; in VS Code, choose the agent in Copilot Chat.

*Planned* (template plan, phase 6): a setup script or copier template that fills in
the names, IRIs, licence and authors in one step.

## Making changes by hand

The repository has many files, but you edit only a few of them. For most
changes:

1. **Edit a source file** (all under `docs/`):

   | To change | Edit |
   |---|---|
   | What the specification says | the text of `docs/dev/index.md` |
   | The profile's name, description, licence or authors | the front matter (between the `---` lines) of `docs/dev/index.md` |
   | A kind of entity and its properties | its page `docs/dev/entities/<Name>.md`, or add a new one (see [Describing entities](#describing-entities)) |
   | Where a type or property outside schema.org comes from | `docs/dev/entities/context.yaml` |
   | A term of the profile's own | the table in `docs/terms/index.md` (see below) |
   | Examples and invalid test crates | `docs/dev/examples/<name>/`, `tests/fixtures/<name>/` |

2. **Regenerate** (needs only the Python packages, see
   [Building and checking locally](#building-and-checking-locally)):

   ```sh
   python scripts/profile_tool.py generate
   ```

   This rewrites the Profile Crate with its MASP rules and the SHACL in
   `docs/dev/profile/`, and the terms crate `docs/terms/ro-crate-metadata.json`. Never edit
   those by hand; a hand edit is lost at the next `generate`. Changing only
   the text of the specification needs no `generate`.

   **Without Python**, skip this step and steps 3 and 4's generated files:
   commit and push your source changes, then on GitHub open *Actions →
   Regenerate profile → Run workflow*, choose your branch and run it. It
   commits the regenerated files to that branch and builds the site again.
   It cannot push to a protected `main`: run it on your pull request's
   branch.

3. **Check**, at least with
   `python scripts/profile_tool.py check` and
   `python scripts/profile_tool.py validate`; the full list is in
   [Building and checking locally](#building-and-checking-locally).

4. **Commit your source changes together with the regenerated files**
   (`docs/dev/profile/`, `docs/terms/ro-crate-metadata.json`), and push or open a pull
   request.

Everything else is made by the GitHub workflow when it builds the site: the
web pages, the rules page of each Profile Crate and the RO-Crate previews.
They are not committed. The workflow also runs `generate` before its checks,
so the site and the validation always follow your sources, even in a commit
whose generated files are out of date. Such a commit is allowed: the
workflow only warns, *Generated files out of date*, and attaches the
regenerated files to the run as the `regenerated-files` artifact, until you
or the *Regenerate profile* workflow commit them. It fails if `generate`
cannot read an entity page, or if `validate` finds an example that no longer
passes or a fixture that no longer fails. Locally, `check` still reports out
of date files as an error. `profile_tool.py release` regenerates them before
it freezes a version.

If you make a property required (MUST), the examples must have it, or
`validate` fails; add a fixture without it, so the rule is tested.

**Adding a term.** Use a schema.org or other existing term when one fits;
add a term of the profile's own only when none does. Add a row to a table in
`docs/terms/index.md` with these columns (the page may have several such
tables, such as one for classes and one for properties):

```markdown
| Term      | Kind     | Description                            | Mappings              | Status |
|-----------|----------|----------------------------------------|-----------------------|--------|
| `LabNote` | class    | A note taken while working in the lab. | close: schema:Article |        |
| `hasNote` | property | A lab note about this sample.          |                       |        |
```

- **Term**: the name, used in crates and on entity pages; the term's IRI is
  `<base>terms#<Term>`, with `<base>` from `extra.profile.base` in
  `mkdocs.yml`.
- **Kind**: `class` (a type), `property`, or `value` (a term used as a value,
  such as one of a list of kinds).
- **Description**: its definition, one sentence or two.
- **Mappings** (optional): related terms in other vocabularies, as
  `exact:`, `close:`, `broad:`, `narrow:` or `related:` followed by one or
  more terms separated by commas, several separated by `;`, such as
  `close: schema:Article; broad: prov:Entity`. They become SKOS mappings
  (`skos:closeMatch`, ...). A term is `prefix:name` or `<https://...>`;
  `schema`, `rdf`, `rdfs`, `owl`, `skos`, `dct` and `prov` are known, others
  go under `prefixes:` in the page's front matter.
- **Status**: empty, or for a term no longer to be used
  `deprecated in <version>, replaced by <Term>` (see
  [Versions, terms and identifiers](#versions-terms-and-identifiers)).

The heading of the page is the term set's name, the paragraph after it its
description, and the front matter holds its licence and date. `generate`
writes the terms crate, `docs/terms/ro-crate-metadata.json`, from the
tables, and the site gives each row the anchor its IRI ends in.

Entity pages can then use the term by its name (`types: [CreativeWork,
LabNote]`, or `hasNote` in the Property column), without an entry in
`context.yaml` (which, if it lists the same name, wins). The Profile Crate
describes the term set and copies the description of each term its rules
use, so a released version records the definitions it was made with. A crate
that uses the terms must map them in its own `@context`, such as
`{"LabNote": "<base>terms#LabNote"}`. Once released, a term is never
removed or changed in meaning.

## Working with a coding agent

The repository is set up for coding agents such as GitHub Copilot, Claude
Code or OpenAI Codex. [AGENTS.md](AGENTS.md) is their instruction card: it
points them to the plan, the ground rules and the skills to load. Copilot
reads `AGENTS.md` itself, and Claude Code reads it through `CLAUDE.md`. If an
agent seems not to know the rules, start your prompt with *Read AGENTS.md
first.*

### The RO-Crate skills

The [RO-Crate Skills](https://github.com/stain/ro-crate-skills) teach the
agent RO-Crate, Profile Crates, MASP rules and the validators. Next to them,
the template's own skill, `.agents/skills/profile-repository/`, teaches it how
this repository works: entity pages, `profile_tool.py`, versions, terms and
what common errors mean. It is maintained here, not in ro-crate-skills: keep
it in step with this file when the way of working changes, and check that it
is still there after updating the other skills.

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
- *Draft the specification in docs/dev/index.md: an overview, the intended use,
  and the requirements with MUST, SHOULD and MAY. Mark what you are unsure
  of with TODO.*
- *Add a requirement that every Person in the crate has an affiliation to an
  Organization, then regenerate the SHACL and the rules page.*
- *Which existing RO-Crate profiles could this profile build on with
  isProfileOf? Check that each one you suggest exists.*
- *Create a minimal example crate in docs/dev/examples/minimal/ and an invalid
  fixture that breaks exactly one requirement, and validate both.*
- *Run all the checks and explain each failure.*
- *Prepare release 0.1.0 following DEVELOPMENT.md, in a branch. Do not tag
  or push.*

## Repository layout

| Path | What |
|---|---|
| `docs/index.md` | The landing page: what the profile is, its versions, its terms |
| `docs/dev/` | The development version: the draft of the next release, where all changes are made |
| `docs/dev/index.md` | The specification |
| `docs/dev/entities/<Name>.md` | One file per kind of entity, with its properties table: shown in the specification's Requirements, and the source of the MASP rules |
| `hooks/entities.py` | Shows the entity pages inside the specification when the site is built |
| `docs/dev/entities/context.yaml` | IRIs of the types and properties the entity pages use that are not schema.org |
| `docs/dev/profile/ro-crate-metadata.json` | The Profile Crate with the MASP rules, generated from the specification's front matter and the entity pages; committed |
| `docs/dev/profile/shacl/<token>/dev/` | SHACL generated from the MASP rules; committed |
| `docs/dev/examples/<name>/` | Example RO-Crates that follow the profile, published on the site |
| `docs/<version>/` | A released version: a frozen copy of `docs/dev/`, never changed |
| `docs/terms/` | The terms, the same for every version: `index.md` (the source, a table of terms) and the generated terms crate `ro-crate-metadata.json` |
| `hooks/terms.py` | Gives each term on the terms page the anchor its IRI ends in |
| `w3id/` | The redirects to submit to w3id.org for permanent identifiers |
| `scripts/profile_tool.py` | Generates the Profile Crate, SHACL and terms crate; releases a version; runs the checks and validators |
| `tests/fixtures/<name>/` | Invalid RO-Crates, each breaking one requirement; not published |
| `mkdocs.yml`, `overrides/main.html` | Site configuration and the FAIR Signposting `<link>`s in each page's `<head>` |
| `docs/.nav.yml`, `docs/<version>/.nav.yml` | The site's menu: released versions are added to it by pattern, with no edit |
| `masp/profile-text.md` | Template of the rules page generated from the Profile Crate's MASP rules, the same rules as the entity pages |
| `scripts/` | `masp_to_shacl.py` (SHACL from MASP rules) and `fix_xlsx_sync.py` (spreadsheet sync) |
| `package.json`, `package-lock.json` | Pinned npm tools: `masp-validate`, `generate-masp-docs`, `rochtml`, `markdownlint-cli2` |
| `requirements.txt` | Python packages: mkdocs and rocrate-validator |
| `.markdownlint-cli2.jsonc` | Which Markdown files are checked, and how |
| `.github/workflows/pages.yml` | Checks, builds and deploys the site |
| `.github/workflows/regenerate.yml` | *Regenerate profile*: run by hand to commit the generated files to a branch |
| `.github/workflows/copilot-setup-steps.yml` | Installs the tools for GitHub Copilot's cloud agent before it starts |
| `AGENTS.md` | Instructions for coding agents (`CLAUDE.md` imports it) |
| `.github/agents/` | Custom Copilot agents: `setup-profile`, `add-entity`, `add-property` |
| `template-dev/` | Only for maintaining the template; deleted when a profile is set up |
| `.agents/skills/profile-repository/` | The skill that tells coding agents how this repository works; part of the template |
| `.agents/skills/ro-crate-*/` | RO-Crate skills for coding agents, pinned; updated with `gh skill install`, see [The RO-Crate skills](#the-ro-crate-skills) |

`<token>` is a short name for the profile, such as `note-taking`, set in
`mkdocs.yml`. rocrate-validator knows a released version as
`<token>-<version>` and requires the version to match the one in the profile
IRI; it knows the development version, whose IRI ends in `dev`, as
`<token>`.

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

# after changing an entity page, the specification's front matter or the terms:
# regenerate the Profile Crate, its SHACL and the terms crate
.venv/bin/python scripts/profile_tool.py generate
# generated files up to date, released versions unchanged, terms not removed
.venv/bin/python scripts/profile_tool.py check
# each example in docs/dev/examples/ must pass masp-validate and
# rocrate-validator, each fixture in tests/fixtures/ must fail both
.venv/bin/python scripts/profile_tool.py validate
```

To run one validator on one crate:

```sh
npx --no-install masp-validate docs/dev/examples/<name>/ro-crate-metadata.json \
  docs/dev/profile/ro-crate-metadata.json
.venv/bin/rocrate-validator validate --no-paging \
  --extra-profiles-path docs/dev/profile/shacl -p <token> docs/dev/examples/<name>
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
exists, there is no rules page.

The workflow runs the same `check` and `validate` as above, after running
`generate` itself: out of date generated files are a warning there, not an
error (see [Making changes by hand](#making-changes-by-hand)).

## Describing entities

An RO-Crate is made of *entities*: the root dataset, the files in it, the
people who made them, the things they are about. A profile says which kinds
of entity a crate has, and which properties each of them must or should
have. In this repository each kind of entity has its own page in
`docs/dev/entities/`, such as `Root.md` for the root dataset or `Note.md` for
a lab note. Readers see them inside the specification, as the subsections of
its *Requirements* section (where `docs/dev/index.md` has the line
`<!-- entities -->`; `hooks/entities.py` puts them there when the site is
built, the root dataset first). The machine-readable rules (the Profile Crate's MASP rules, and from them the
SHACL shapes that rocrate-validator uses) are generated from them, so the two
always agree.

An entity page looks like this:

```markdown
---
types: [File, NoteDigitalDocument]
---

# Lab note

A note taken while working in the lab.

More explanation, examples and advice, for readers only.

## Properties

| Property      | Level  | Count | Value                             | Description              |
|---------------|--------|-------|-----------------------------------|--------------------------|
| `name`        | MUST   | 1     | text                              | A title for the note.    |
| `dateCreated` | MUST   | 1     | date                              | When the note was taken. |
| `author`      | MUST   | 1..*  | [Person](Person.md)               | Who took the note.       |
| `about`       | SHOULD | 1..*  | [Biological sample](BioSample.md) | The samples it is about. |
```

- **At the top, between the `---` lines**: `types`, the `@type` values that
  make an entity this kind of entity (as written in crates; an entity must
  have all of them); `root: true` on the page for the root dataset;
  optionally `count`, how many of these a crate has, such as `1..*`; and
  `class`, a name for the rule if not the file name.
- **The `# heading`** is the name readers see; **the first paragraph** is
  the short description that also goes into the rules. Anything after it is
  for readers only.
- **The Properties table**, one row per property:
  - *Property*: the property as written in crates (`name`, `author`).
  - *Level*: `MUST`, `SHOULD` or `MAY`. Only MUST is enforced by the
    validators; SHOULD and MAY are recommendations, shown in the description.
  - *Count*: how many values, `1`, `0..1`, `1..*` or `0..*`.
  - *Value*: `text`, `date`, `datetime`, `number`, `integer`, `boolean` or
    `url`; a link to another entity page (the value must be that kind of
    entity); `this profile` (the profile's IRI); `any IRI`; an `<IRI>`; a
    `"literal"`; or a `/regex/`. Combine alternatives with `or`. Leave it
    empty to accept any value.
  - *Description*: what the property means for this kind of entity.
- **Words that are not schema.org**: a type or property without a prefix is
  schema.org (`name` is `http://schema.org/name`). List any other, as written
  in crates, with its IRI in `entities/context.yaml`, such as
  `conformsTo: dct:conformsTo` or `BioSample: bioschemas:BioSample`, with
  their prefixes.

A new page appears in the specification, and in the menu's outline of it,
by itself. The profile's own details (name, description, licence,
authors) are at the top of `docs/dev/index.md`. After any change, run
`python scripts/profile_tool.py generate`, then `validate`. With Copilot,
the *add-entity* and *add-property* agents do this for you.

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

## Versions, terms and identifiers

The site has one landing page, one folder per version, and the terms:

| Site path | IRI | Source |
|---|---|---|
| `/` | `<base>` | `docs/index.md`: what the profile is, its versions and terms |
| `/dev/` | `<base>dev` | `docs/dev/`: the development version, the draft of the next release |
| `/<version>/` | `<base><version>` | `docs/<version>/`: a released version, frozen |
| `/terms/` | `<base>terms#<Name>` for each term | `docs/terms/index.md` |

`<base>` is `extra.profile.base` in `mkdocs.yml`. A crate that follows the
profile lists a version's IRI in `conformsTo`: a released one, or `<base>dev`
while trying out the draft.

**Released versions are frozen.** Releasing copies `docs/dev/` to
`docs/<version>/`, which is then never changed, so every version stays
online at its own address and its identifiers keep resolving. Fixes go into
the next version. The check (`profile_tool.py check`, run in CI) fails if a
released folder differs from its release tag.

**Terms are outside the versions.** A term's IRI is `<base>terms#<Name>`,
the same in every version, and a term never changes meaning. To replace a
term, add the new one and mark the old one deprecated in its Status column,
with the version it is deprecated in and the term that replaces it:

```markdown
| `OldNote` | class | An earlier name for a lab note. | | deprecated in 0.2, replaced by `LabNote` |
```

In the terms crate this becomes `"owl:deprecated": true`, `dct:isReplacedBy`
the new term and `skos:historyNote` "Deprecated in 0.2.". A term with no
successor is `deprecated in 0.2`.

The check fails if a term of any released version is missing or lost a type,
or if a Profile Crate or example uses a term the terms page does not define;
it warns if a released term's description changed. `generate` fails on a
row it cannot read, naming the term and the problem.

## Permanent identifiers (w3id)

GitHub Pages URLs change if the repository moves, so register a namespace at
[w3id.org](https://w3id.org/), such as `https://w3id.org/<profile>/`, before
the first release:

1. Fork [perma-id/w3id.org](https://github.com/perma-id/w3id.org) and add a
   folder `<profile>/` with this repository's `w3id/.htaccess` and
   `w3id/README.md`, replacing `PROFILE`, `OWNER` and `REPOSITORY`, and the
   maintainers' contacts in the README.
2. Open a pull request. The w3id maintainers review it, usually within days.
3. Once merged, set `extra.profile.base` in `mkdocs.yml` to
   `https://w3id.org/<profile>/`, replace the old base in `docs/dev/` and
   `docs/terms/` (released versions keep theirs), regenerate the SHACL and
   the terms crate, and run the checks.

The redirects send `https://w3id.org/<profile>/<path>` to the same path on
GitHub Pages: the landing page, versions, `dev` and the terms page (a term's
`#Name` is kept by the browser). A request for JSON-LD
(`Accept: application/ld+json`) for a version or `dev` gets its Profile
Crate, and for `terms` the terms crate.

## Releasing a version

Before the first release:

- Register the w3id namespace (see [Permanent identifiers](#permanent-identifiers-w3id)),
  so the released IRIs are permanent from the start.
- Turn on the repository at Zenodo: log in at <https://zenodo.org/> with
  GitHub, open *Account → GitHub*, and flip the switch for the repository.
  Each GitHub release then becomes a new version of one Zenodo record with
  its own DOI. Zenodo takes the record's metadata from `CITATION.cff` (or
  `.zenodo.json`) in the tagged commit; *planned*: add `CITATION.cff`.

For each release:

1. On a branch, freeze the development version:

   ```sh
   python scripts/profile_tool.py release <version>
   ```

   This copies `docs/dev/` to `docs/<version>/`, rewrites the IRIs from
   `<base>dev` to `<base><version>`, sets the version, release date and
   status in the copy's front matter and Profile Crate, generates its SHACL
   in `profile/shacl/<token>/<version>/`, and lists the version on the
   landing page. Review the result, add a changelog entry, run the checks,
   and merge.
2. Tag the merge commit on `main` with the version, and push the tag:

   ```sh
   git switch main && git pull
   git tag -a <version> -m "<profile name> <version>"
   git push origin <version>
   ```

   From then on the check fails if `docs/<version>/` changes.
3. On GitHub, *Releases → Draft a new release*, choose the tag, and publish
   it. Zenodo mints the version DOI within a few minutes.
4. Add the DOI where readers need it: the README and the development
   version. A release cannot contain its own GitHub-minted DOI; the Zenodo
   *concept* DOI, which always resolves to the latest version, can be added
   after the first release. To have the DOI in the released files, upload
   the release to Zenodo by hand instead of through the GitHub integration,
   reserving the DOI on Zenodo's upload form before writing it into the
   files.

The development version continues in `docs/dev/`, unchanged by the release.
