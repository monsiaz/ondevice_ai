"""Draws the Open Graph images and the icons with headless Chrome. Run by hand: the PNG files are committed."""
import subprocess
import tempfile
from html import escape
from pathlib import Path

from .site import ROOT, SITE

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
KINDS = ("home", "features", "models", "devices", "guides", "compare", "reference")


def shoot(html, width, height, target):
    with tempfile.TemporaryDirectory() as folder:
        page = Path(folder) / "page.html"
        page.write_text(html, encoding="utf-8")
        command = [CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                   f"--user-data-dir={folder}/profile", f"--window-size={width},{height}",
                   f"--screenshot={target}", page.as_uri()]
        target.unlink(missing_ok=True)
        for _ in range(4):
            try:
                subprocess.run(command, capture_output=True, timeout=40)
            except subprocess.TimeoutExpired:
                continue
            if target.exists():
                return
        raise RuntimeError(f"Chrome did not write {target}")


def card(site, lang, kind):
    locale = site.locales[lang]
    mark = (SITE / "assets" / "mark.svg").read_text(encoding="utf-8").replace("#E6EBF5", "#0F1B3D")
    return f"""<!doctype html><meta charset="utf-8"><style>
html,body{{margin:0;width:1200px;height:630px;background:#E9EDF3;color:#0F1B3D;font-family:system-ui,-apple-system,"Helvetica Neue",sans-serif}}
.name{{position:absolute;left:90px;top:80px;font-size:34px;font-weight:600;letter-spacing:-.01em}}
.kind{{position:absolute;left:90px;top:128px;font-size:28px;color:#46526F}}
h1{{position:absolute;left:90px;right:330px;bottom:150px;margin:0;font-size:76px;line-height:1.04;font-weight:600;letter-spacing:-.03em}}
.line{{position:absolute;left:90px;right:90px;bottom:118px;height:3px;background:#0F1B3D}}
svg{{position:absolute;right:110px;bottom:119px;width:230px}}
</style><div class="name">{site.config["siteName"]}</div><div class="kind">{escape(locale.t("og.kind." + kind))}</div>
<h1>{escape(locale.t("og.line." + kind))}</h1><div class="line"></div>{mark}"""


def icon(size):
    art = (SITE / "assets" / "app-icon.svg").as_uri()
    return f"""<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;background:#E9EDF3}}
img{{display:block;width:{size}px;height:{size}px}}</style><img src="{art}" alt="">"""


def render(site):
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    for lang in site.languages:
        for kind in KINDS:
            shoot(card(site, lang, kind), 1200, 630, assets / f"og-{kind}-{lang}.png")
    shoot(icon(180), 180, 180, assets / "apple-touch-icon.png")
    subprocess.run(["sips", "-z", "64", "64", str(assets / "apple-touch-icon.png"), "--out", str(assets / "favicon.png")],
                   check=True, capture_output=True)
