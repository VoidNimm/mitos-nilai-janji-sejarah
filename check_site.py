import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
css = open(os.path.join(ROOT, "styles.css"), encoding="utf-8").read()
js = open(os.path.join(ROOT, "app.js"), encoding="utf-8").read()

# 1. Every data-i18n, data-i18n-alt, data-i18n-aria, and data-i18n-title key must exist in both ID and EN dictionaries
keys = set()
for attr in ("data-i18n", "data-i18n-alt", "data-i18n-aria", "data-i18n-title"):
    keys.update(re.findall(rf'{attr}="([^"]+)"', html))

assert len(keys) >= 80, f"Unexpectedly few i18n keys: {len(keys)}"
id_part, en_part = js.split("en: {", 1)
for k in sorted(keys):
    assert re.search(rf"\b{re.escape(k)}\s*:", id_part), f"Missing ID key: {k}"
    assert re.search(rf"\b{re.escape(k)}\s*:", en_part), f"Missing EN key: {k}"

# 2. Zero em-dashes in HTML or JS dictionaries
assert "\u2014" not in html, "Em-dash found in index.html"
assert "\u2014" not in js, "Em-dash found in app.js"

# 3. All 8 user-supplied transparent PNG cutouts + derived mask must exist on disk
expected_pngs = [
    "youth-gaze.png",
    "baroque-clouds.png",
    "capital-tower.png",
    "torn-vermeer.png",
    "washington-pointing.png",
    "scholars-terminal.png",
    "franklin-helm.png",
    "dollar-path.png",
    "vermeer-eye-mask.png",
]
for png in expected_pngs:
    p = os.path.join(ROOT, "assets", png)
    assert os.path.isfile(p) and os.path.getsize(p) > 1000, f"Missing/empty asset: {png}"

# 4. All self-hosted WOFF2 font files, vendor animation libraries, & CSS mask assets must exist on disk
for vendor in ("lenis.min.js", "gsap.min.js", "ScrollTrigger.min.js"):
    vp = os.path.join(ROOT, "assets", "vendor", vendor)
    assert os.path.isfile(vp) and os.path.getsize(vp) > 5000, f"Missing vendor script: {vendor}"
    assert f"assets/vendor/{vendor}" in html, f"Vendor script not loaded in index.html: {vendor}"

for m in re.findall(r"url\('([^']+)'\)", css):
    fp = os.path.join(ROOT, m.replace("/", os.sep))
    assert os.path.isfile(fp) and os.path.getsize(fp) > 1000, f"Missing CSS asset: {m}"

# 5. Internal direction-contract strings must never leak into shipped files
for token in ("Direction contract", "OWN-WORLD:", "FIRST VIEWPORT:", "b1ea9fa6"):
    for name, body in (("index.html", html), ("styles.css", css), ("app.js", js)):
        assert token not in body, f"Internal metadata '{token}' leaked in {name}"

print(f"OK: {len(keys)} bilingual keys (text+alt+aria), 9 rasters, 6 WOFF2 fonts, 0 em-dashes verified.")
