#!/usr/bin/env python3
"""Fails when a String Catalog and the Swift sources disagree, or a language is incomplete.

usage: check-strings.py CATALOG.xcstrings SOURCE_DIR [SOURCE_DIR ...] [--languages en,fr,...]
"""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path

LANGUAGES = ["en", "fr", "es", "de", "zh-Hans", "it", "pt-BR", "ja", "ko", "nl"]
KEY = re.compile(r'"([a-z][A-Za-z0-9]*(?:\.[A-Za-z0-9_]+)+)(?: [^"]*)?"')
POSITION = re.compile(r"%\d+\$")
FILE_NAME = re.compile(r"\.(json|txt|swift|xcstrings)$")
PLACEHOLDER = re.compile(r"%(?:\d+\$)?(?:l{0,2}[@dfs])")


def used_keys(folders: list[Path]) -> set[str]:
    found: set[str] = set()
    for folder in folders:
        for source in [*folder.rglob("*.swift"), *folder.rglob("*.json")]:
            found.update(match.group(1) for match in KEY.finditer(source.read_text()))
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("catalog", type=Path)
    parser.add_argument("sources", type=Path, nargs="+")
    parser.add_argument("--languages", default=",".join(LANGUAGES))
    arguments = parser.parse_args()
    languages = arguments.languages.split(",")

    strings = json.loads(arguments.catalog.read_text())["strings"]
    problems: list[str] = []
    for key, entry in strings.items():
        values = {
            language: entry.get("localizations", {}).get(language, {}).get("stringUnit", {})
            for language in languages
        }
        for language, unit in values.items():
            if unit.get("state") != "translated" or not unit.get("value", "").strip():
                problems.append(f"{key}: {language} missing")
        shapes = {
            language: sorted(POSITION.sub("%", found) for found in PLACEHOLDER.findall(unit.get("value", "")))
            for language, unit in values.items()
        }
        if len({tuple(shape) for shape in shapes.values()}) > 1:
            problems.append(f"{key}: placeholders differ {shapes}")

    declared = {key.split(" ")[0] for key in strings}
    # SF Symbol and file names look like keys; only names in a namespace the catalog knows count.
    namespaces = {key.split(".")[0] for key in declared}
    used = {
        key
        for key in used_keys(arguments.sources)
        if key.split(".")[0] in namespaces and not FILE_NAME.search(key)
    }
    problems += [f"{key}: used in code, absent from the catalog" for key in sorted(used - declared)]
    problems += [f"{key}: in the catalog, never used" for key in sorted(declared - used)]

    print("\n".join(problems) or f"{len(strings)} keys complete in {', '.join(languages)}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
