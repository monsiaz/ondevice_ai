#!/usr/bin/env python3
"""Builds the site at the root of the repository from data/ and site/content/."""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from gen import og, outputs, render_devices, render_home, render_models, render_written  # noqa: E402
from gen.site import Site  # noqa: E402


def build(with_og=False):
    site = Site()
    for lang in site.languages:
        render_written.register(site, lang)
        render_models.register(site, lang)
        render_devices.register(site, lang)
        render_home.register(site, lang)
    outputs.clean(site)
    outputs.assets(site)
    outputs.pages(site)
    outputs.relays(site)
    outputs.not_found(site)
    outputs.sitemaps(site)
    outputs.llms(site)
    if with_og:
        og.render(site)
    return outputs.report(site)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--og", action="store_true", help="redraw the Open Graph images and icons with headless Chrome")
    counts = build(parser.parse_args().og)
    for lang, count in counts.items():
        print(lang, count["total"], count["byKind"])


if __name__ == "__main__":
    main()
