---
# The profile's metadata, from which the Profile Crate is generated
profile:
  name: "TODO: profile name"
  description: "TODO: one sentence on which RO-Crates follow this profile."
  license: {id: "http://spdx.org/licenses/Apache-2.0", name: Apache License 2.0}
  authors:
    - {name: "TODO: name", id: "https://orcid.org/TODO"}
date: 2026-12-03
version: dev
status: draft
permalink: https://example.org/TODO-profile/dev
signposting:
  - {rel: describedby, href: profile/ro-crate-metadata.json, type: application/ld+json, profile: 'https://w3id.org/ro/crate'}
  - {rel: cite-as, href: 'https://example.org/TODO-profile/dev'}
  - {rel: license, href: 'http://spdx.org/licenses/Apache-2.0'}
  - {rel: type, href: 'https://schema.org/CreativeWork'}
  - {rel: type, href: 'https://schema.org/AboutPage'}
---

# TODO: profile name

This page is the placeholder for the profile's specification, in its
development version. See `DEVELOPMENT.md` in the repository for how to start
a profile from the template.

It will hold:

* the profile's name, authors and licence (the version, status and permalink
  are shown from the front matter above);
* links to its Profile Crate (`profile/ro-crate-metadata.json`), the
  Profile Crate's preview and the rules generated from its MASP rules;
* the specification text, with requirement levels (MUST, SHOULD, MAY), and
  links to the entity pages that state them precisely, such as the
  [root data entity](entities/Root.md);
* the terms it uses, from the profile's [terms](../terms/index.md) and from
  external vocabularies and standards;
* example RO-Crates, in `examples/<name>/`.
