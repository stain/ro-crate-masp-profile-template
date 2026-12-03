---
types: [Dataset]
root: true
---

# Root data entity

The root data entity of an RO-Crate that follows this profile: the dataset
the crate describes.

This is the "hello world" shape of the template. Change it, and add a file
like this one in `shapes/` for each kind of entity the profile has
requirements for (see "Writing shapes" in `DEVELOPMENT.md`).

## Properties

| Property      | Level | Count | Value        | Description                                        |
|---------------|-------|-------|--------------|----------------------------------------------------|
| `name`        | MUST  | 1     | text         | A short name for the dataset.                      |
| `description` | MUST  | 1     | text         | What the dataset is, for someone who finds it.     |
| `license`     | MUST  | 1..*  |              | The licence of the dataset, as a URL or an entity. |
| `conformsTo`  | MUST  | 1..*  | this profile | This profile's IRI, among any others.              |
