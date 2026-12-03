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
   - `README.md`: what the profile is for, and its licence.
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

*Planned* (template plan, phase 6): a setup script or copier template that fills in
the names, IRIs, licence and authors in one step.

## Repository layout

| Path | What |
|---|---|
| `docs/` | The site: the specification (`index.md`) and, *planned*, the Profile Crate in `docs/profile/`, terms and examples |
| `mkdocs.yml`, `overrides/main.html` | Site configuration and the FAIR Signposting `<link>`s in each page's `<head>` |
| `masp/profile-text.md` | Template of the rules page generated from the Profile Crate's MASP rules |
| `scripts/` | `masp_to_shacl.py` (SHACL from MASP rules) and `fix_xlsx_sync.py` (spreadsheet sync) |
| `.github/workflows/pages.yml` | Checks, builds and deploys the site |
| `requirements.txt` | Python packages for the site |
| `AGENTS.md` | Instructions for coding agents (`CLAUDE.md` imports it) |
| `template-dev/` | Only for maintaining the template; deleted when a profile is set up |
| `.agents/skills/` | RO-Crate skills for coding agents, pinned; installed and updated with `gh skill install`, see the README |

Generated files (the site, rules pages, RO-Crate previews, SHACL) are not
edited by hand: change their source and regenerate.

## Building and checking locally

Requirements: Python 3.12 and Node.js 22.

```sh
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/mkdocs serve            # preview on http://127.0.0.1:8000/
```

Before pushing, run the checks the workflow runs:

```sh
npx --yes markdownlint-cli2@0.24.2 'docs/**/*.md' 'masp/*.md' '*.md' 'template-dev/*.md'
.venv/bin/mkdocs build --strict
```

`--strict` turns warnings, such as a link to a page that does not exist,
into errors.

The workflow also generates the rules page of each Profile Crate with
`generate-masp-docs` and an RO-Crate preview of each `ro-crate-metadata.json`
with `rochtml`; the commands, with their pinned versions, are in
`.github/workflows/pages.yml`. Until a Profile Crate exists in
`docs/profile/`, the rules step only warns.

*Planned* (template plan, phase 3): a single build script that runs every check,
including `masp-validate` and rocrate-validator on the examples and fixtures,
so that local runs and CI do the same.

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
