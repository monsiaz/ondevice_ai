"""Reads the written pages: site/content/<lang>/<section>/<id>.md."""
from pathlib import Path

CONTENT = Path(__file__).resolve().parent.parent / "content"
REQUIRED = ("slug", "title", "h1", "description", "updated")


def parse(text, path):
    head, separator, body = text.partition("\n---\n")
    if not separator:
        raise ValueError(f"{path}: no --- line after the header")
    fields = {}
    for line in head.strip().split("\n"):
        key, colon, value = line.partition(":")
        if not colon:
            raise ValueError(f"{path}: header line without a colon: {line!r}")
        fields[key.strip()] = value.strip()
    missing = [key for key in REQUIRED if not fields.get(key)]
    if missing:
        raise ValueError(f"{path}: missing {', '.join(missing)}")
    fields["related"] = [item.strip() for item in fields.get("related", "").split(",") if item.strip()]
    fields["body"] = body
    return fields


def load(lang):
    """Page id -> fields. `guides/index.md` is the page `guides`, `glossary.md` is `glossary`."""
    pages = {}
    root = CONTENT / lang
    for path in sorted(root.rglob("*.md")):
        relative = path.relative_to(root).with_suffix("")
        parts = relative.parts
        page_id = parts[0] if parts[-1] == "index" else "/".join(parts)
        pages[page_id] = parse(path.read_text(encoding="utf-8"), path)
    return pages
