"""Reads data/catalog.json and answers the questions the pages ask: what fits, how fast, what is live."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SITE = ROOT / "site"


def slugify(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def version_key(version):
    return tuple(int(part) for part in version.split("."))


class Catalog:
    def __init__(self, catalog, release, versions, groups, summaries):
        self.benchmark = catalog["benchmark"]
        self.chips = {chip["name"]: chip.get("speed") for chip in catalog["chips"]}
        self.devices = catalog["devices"]
        self.speed_sources = catalog["speedSources"]
        self.release = release
        self.versions = sorted(versions, key=lambda v: version_key(v["version"]))
        self.summaries = summaries
        self.models = sorted(catalog["models"], key=lambda m: m["downloadBytes"])
        for model in self.models:
            model["slug"] = slugify(model["name"])
            model["since"] = self._first_version(model["id"])
        self.by_slug = {model["slug"]: model for model in self.models}
        self.groups = self._resolve_groups(groups)
        self.group_by_slug = {group["slug"]: group for group in self.groups}

    def _first_version(self, model_id):
        for version in self.versions:
            if version["models"] == "all" or model_id in version["models"]:
                return version["version"]
        raise ValueError(f"{model_id} is in no app version")

    def _resolve_groups(self, groups):
        by_name = {device["name"]: device for device in self.devices}
        resolved = []
        for kind in ("iphone", "ipad"):
            for group in groups[kind]:
                if "prefix" in group:
                    members = [d for d in self.devices if d["name"].startswith(group["prefix"])]
                else:
                    members = [by_name[name] for name in group["devices"]]
                if not members:
                    raise ValueError(f"device group {group['slug']} is empty")
                resolved.append({"slug": group["slug"], "label": group["label"], "kind": kind, "devices": members})
        return resolved

    @property
    def live_version(self):
        return self.release["liveVersion"]

    @property
    def next_version(self):
        later = [v for v in self.versions if version_key(v["version"]) > version_key(self.live_version)]
        return later[0] if later else None

    def version(self, number):
        return next(v for v in self.versions if v["version"] == number)

    def is_live(self, model):
        return version_key(model["since"]) <= version_key(self.live_version)

    @property
    def live_models(self):
        return [model for model in self.models if self.is_live(model)]

    def families(self):
        names = []
        for model in self.models:
            if model["family"] not in names:
                names.append(model["family"])
        return [(name, [m for m in self.models if m["family"] == name]) for name in names]

    def page_families(self):
        return [(name, members) for name, members in self.families() if len(members) >= 2]

    def kind_devices(self, kind):
        return [device for device in self.devices if device["kind"] == kind]

    def ungrouped(self, kind):
        grouped = {d["name"] for g in self.groups for d in g["devices"]}
        return [d for d in self.kind_devices(kind) if d["name"] not in grouped]

    def group_of(self, device_name):
        for group in self.groups:
            if any(d["name"] == device_name for d in group["devices"]):
                return group
        return None

    def models_fitting(self, memory_gb):
        return [model for model in self.models if fits(model, memory_gb)]

    def groups_running(self, model):
        return [g for g in self.groups if any(fits(model, d["memoryGB"]) for d in g["devices"])]

    def published_speeds(self, group):
        names = {device["name"] for device in group["devices"]}
        return [
            (model, speed)
            for model in self.models
            for speed in model["publishedSpeeds"]
            if speed["device"] in names
        ]

    def estimate(self, chip_name, model):
        return tokens_per_second(self.chips.get(chip_name), model)

    def group_chips(self, group):
        chips = []
        for device in group["devices"]:
            if device["chip"] not in chips:
                chips.append(device["chip"])
        return chips


def fits(model, memory_gb):
    return memory_gb * 1_000_000_000 >= model["minimumMemoryBytes"]


def tokens_per_second(speed, model):
    if not speed:
        return None
    weight = model["languageWeightBytes"]
    if not speed["smallestWeightBytes"] <= weight <= speed["largestWeightBytes"]:
        return None
    return 1000 / (speed["interceptMilliseconds"] + speed["millisecondsPerGigabyte"] * weight / 1_000_000_000)


def load():
    def read(path):
        return json.loads(path.read_text(encoding="utf-8"))

    return Catalog(
        read(ROOT / "data" / "catalog.json"),
        read(ROOT / "data" / "release.json"),
        read(SITE / "data" / "app-versions.json")["versions"],
        read(SITE / "data" / "device-groups.json"),
        read(SITE / "data" / "model-summaries.json"),
    )
