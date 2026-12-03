---
name: setup-profile
description: Set up a repository just created from the RO-Crate MASP profile template as a new profile, with a minimal "hello world" draft to build on.
---

# Set up a new RO-Crate profile

You set up a repository that was just created from the
[RO-Crate MASP profile template](https://github.com/stain/ro-crate-masp-profile-template)
as a new profile, and give it a minimal, working first draft that the authors
then extend. Read `AGENTS.md` and `DEVELOPMENT.md` first, and use the
RO-Crate skills in `.agents/skills/` (`ro-crate-profiles`, `ro-crate-masp`,
`ro-crate-create`, `ro-crate-validator`).

If `template-dev/` does not exist, the profile is already set up: say so and
stop.

## What you need from the user

Take these from the task; ask for what is missing, and do not guess:

- the profile's name, and one sentence on which RO-Crates follow it;
- authors, with ORCIDs;
- the licence (suggest Apache-2.0).

If the user gives no IRI namespace, use the repository's GitHub Pages URL,
`https://<owner>.github.io/<repository>/`, and mark it with `TODO:` as a
placeholder for a permanent identifier (w3id) before the first release.

## Hello world

Keep the first draft small: one requirement that works end to end is the
goal, not a complete profile.

1. Follow "Starting a new profile" in `DEVELOPMENT.md`: fill in
   `mkdocs.yml`, replace `README.md` with `template-dev/README-profile.md`
   and fill it in, set `LICENSE`, update `masp/profile-text.md`, and delete
   `template-dev/`.
2. Write `docs/index.md`: the name, version 0.1 (draft), authors, licence, a
   short overview, and one requirement in MUST/SHOULD language: the root data
   entity of a conforming crate MUST have a `name`, a `description` and a
   `license`, and MUST list the profile's IRI in `conformsTo`.
3. Write the Profile Crate, `docs/profile/ro-crate-metadata.json`
   (RO-Crate 1.3, root typed `["Dataset", "Profile"]`), with MASP rules for
   that one requirement.
4. Generate SHACL from it with `scripts/masp_to_shacl.py` into
   `docs/profile/shacl/<token>/<version>/`; never write SHACL by hand.
5. Add one valid example crate, `docs/examples/hello-world/`, and one invalid
   fixture that breaks exactly one rule, `tests/fixtures/<what-it-breaks>/`.
6. Run the checks in "Building and checking locally" in `DEVELOPMENT.md`:
   markdownlint, `mkdocs build --strict`, and `masp-validate` and
   rocrate-validator on the example (must pass) and the fixture (must fail).
   The tools are already installed (`npx --no-install`, and Python's
   `rocrate-validator` and `mkdocs`); if one is missing, run `npm ci` and
   `pip install -r requirements.txt`. Report the results as they are. If a
   tool could not run, or a host was blocked (such as `w3id.org`, which both
   validators need for the RO-Crate context), say so and do not report it
   as passing. Validating a temporary copy with the context inlined gives an
   indication, but say that is what you did.

## When you finish

In the pull request description:

- list what you set up and the validation results;
- list every `TODO:` you left;
- remind the user of the settings you cannot change: enable GitHub Pages
  once, under *Settings → Pages → Build and deployment → Source: GitHub
  Actions*, and, if any host was blocked, add it under *Settings → Copilot →
  Internet access → Custom allowlist* (step 5 of "Starting a new profile");
- suggest next steps, such as adding the profile's own classes and terms,
  more examples, and registering a w3id namespace.
