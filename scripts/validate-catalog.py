#!/usr/bin/env python3
"""Check that data/catalog.json is well-formed. Exits 1 and lists every problem found."""
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

DATA = Path(__file__).resolve().parent.parent / "data"


def is_url(value):
    parsed = urlparse(value) if isinstance(value, str) else None
    return bool(parsed and parsed.scheme == "https" and "." in parsed.netloc)


def model_problems(model, question_count):
    label = model.get("id") or model.get("name") or "model without id"
    for field in ("id", "name", "publisher"):
        if not isinstance(model.get(field), str) or not model[field].strip():
            yield f"{label}: missing {field}"
    size = model.get("downloadBytes")
    if not isinstance(size, int) or size <= 0:
        yield f"{label}: downloadBytes must be a positive integer"
    licence = model.get("license") or {}
    if not licence.get("name"):
        yield f"{label}: missing license name"
    if not is_url(licence.get("url")):
        yield f"{label}: license url is not an https URL"
    for speed in model.get("publishedSpeeds", []):
        if not is_url(speed.get("url")):
            yield f"{label}: published speed without a source URL"
    total = model.get("benchmark", {}).get("qualityTotal")
    if total is not None and total != question_count:
        yield f"{label}: qualityTotal is {total}, quality-questions.json has {question_count}"


def device_problems(device, chip_names):
    label = device.get("name") or "device without name"
    if not device.get("name"):
        yield "device without name"
    if device.get("chip") not in chip_names:
        yield f"{label}: chip {device.get('chip')!r} is not in chips"
    memory = device.get("memoryGB")
    if not isinstance(memory, (int, float)) or memory <= 0:
        yield f"{label}: memoryGB must be a positive number"


def main():
    catalog = json.loads((DATA / "catalog.json").read_text(encoding="utf-8"))
    questions = json.loads((DATA / "quality-questions.json").read_text(encoding="utf-8"))
    models = catalog.get("models", [])
    devices = catalog.get("devices", [])
    chip_names = {chip.get("name") for chip in catalog.get("chips", [])}

    problems = []
    if not models:
        problems.append("catalog has no models")
    if not devices:
        problems.append("catalog has no devices")
    ids = [model.get("id") for model in models]
    problems += [f"{i}: listed twice" for i in sorted({i for i in ids if ids.count(i) > 1})]
    for model in models:
        problems += model_problems(model, len(questions))
    for device in devices:
        problems += device_problems(device, chip_names)
    for source in catalog.get("speedSources", []):
        if not is_url(source.get("url")):
            problems.append(f"speed source {source.get('name')!r}: url is not an https URL")

    for problem in problems:
        print(problem, file=sys.stderr)
    if problems:
        return 1
    print(f"catalog.json: {len(models)} models, {len(devices)} devices, {len(questions)} questions, no problem found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
