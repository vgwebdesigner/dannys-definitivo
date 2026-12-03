# -*- coding: utf-8 -*-
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHOT = {
    "pole-climb.jpg": "climb",
    "pole-hold.jpg": "hold",
    "pole-split.jpg": "split",
    "pole-invert-studio.jpg": "invert",
    "pole-duo-invert.jpg": "duo-invert",
    "pole-duo.jpg": "duo",
    "pole-handstand.jpg": "handstand",
    "daniela-pole.png": "portrait",
    "daniela-kneel.jpg": "kneel",
    "daniela-floor.jpg": "floor",
    "expressive-boots.png": "boots",
}
pat = re.compile(
    r'<div class="([^"]*ph-shot[^"]*)"([^>]*)>\s*<img src="([^"]+)"',
    re.M,
)
n = 0
for p in ROOT.rglob("*.html"):
    if ".git" in p.parts:
        continue
    t = p.read_text(encoding="utf-8")

    def add(m):
        cls, rest, src = m.group(1), m.group(2), m.group(3)
        if "data-shot=" in rest:
            return m.group(0)
        name = src.rsplit("/", 1)[-1]
        shot = SHOT.get(name)
        if not shot:
            return m.group(0)
        return f'<div class="{cls}" data-shot="{shot}"{rest}>\n        <img src="{src}"'

    t2 = pat.sub(add, t)
    if t2 != t:
        p.write_text(t2, encoding="utf-8")
        n += 1
        print(p.relative_to(ROOT))
print("updated", n)
