"""mkdocs hook: anchors for the terms on the terms page.

docs/terms/index.md is the source of the profile's terms
(scripts/profile_tool.py): each row of a table with the columns
Term | Kind | Description | Mappings | Status is a term, whose IRI is
<base>terms#<Term>. This hook gives each such row the anchor its IRI ends in,
and links the terms named in the Status column ("replaced by `LabNote`").
"""
import re

COLUMNS = ["term", "kind", "description", "mappings", "status"]


def _cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri != "terms/index.md":
        return markdown
    lines, header = markdown.splitlines(), None
    for n, line in enumerate(lines):
        if not line.startswith("|"):
            header = None
            continue
        if header is None:
            header = [c.lower() for c in _cells(line)]
            continue
        row = _cells(line)
        if header[:len(COLUMNS)] != COLUMNS or all(re.fullmatch(r":?-+:?", c) for c in row):
            continue
        name = row[0].replace("`", "").strip()
        row[0] = f'<a id="{name}"></a>{row[0]}'
        if len(row) > 4:
            row[4] = re.sub(r"(replaced by\s+)`([A-Za-z_][\w.-]*)`", r"\1[`\2`](#\2)", row[4])
        lines[n] = "| " + " | ".join(row) + " |"
    return "\n".join(lines) + "\n"
