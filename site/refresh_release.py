#!/usr/bin/env python3
"""Writes data/release.json from the App Store: the version that is live decides what the site calls available."""
import json
import sys
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "site" / "config.json").read_text(encoding="utf-8"))
SOURCE = f"https://itunes.apple.com/lookup?id={CONFIG['appStoreId']}&country=us"


def read_listing():
    with urllib.request.urlopen(SOURCE, timeout=20) as response:
        results = json.loads(response.read().decode("utf-8"), strict=False)["results"]
    if not results:
        raise SystemExit("the App Store returned no app for this id")
    return results[0]


def release_from(listing, today):
    version = listing["version"]
    if not all(part.isdigit() for part in version.split(".")):
        raise SystemExit(f"unexpected version {version!r}")
    return {
        "liveVersion": version,
        "releasedOn": listing["currentVersionReleaseDate"][:10],
        "checkedOn": today,
        "minimumOsVersion": listing["minimumOsVersion"],
        "price": listing["price"],
        "currency": listing["currency"],
        "ratingCount": int(listing.get("userRatingCount", 0)),
        "averageRating": float(listing.get("averageUserRating", 0)),
        "source": SOURCE,
    }


def main():
    release = release_from(read_listing(), date.today().isoformat())
    path = ROOT / "data" / "release.json"
    path.write_text(json.dumps(release, indent=2) + "\n", encoding="utf-8")
    print(f"live version {release['liveVersion']} since {release['releasedOn']}, {release['ratingCount']} ratings")


if __name__ == "__main__":
    sys.exit(main())
