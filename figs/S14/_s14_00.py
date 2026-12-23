"""Shared by the figures of the front and the back matter of S14: the chapters and what each one uses, the things of the home
labs, and small icons for the safety page.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import math
import re
from pathlib import Path

from chb.figlib import tint

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content" / "S14-bonding-and-structure"

PARTS = [("Bonds of charge", [1, 2, 3]), ("Molecules", [4, 5, 6, 7]), ("Many atoms, many molecules", [8, 9, 10, 11, 12])]
TITLES = {1: "Why Atoms Stick", 2: "Give and Take", 3: "The First Look Inside a Crystal", 4: "Sharing", 5: "Unequal Sharing", 6: "The Shape of a Molecule",
          7: "Flat Rings", 8: "A Sea of Electrons", 9: "Weak Forces, Big Results", 10: "The Hydrogen Bond", 11: "Giants", 12: "From Structure to Property"}
assert [n for _, chs in PARTS for n in chs] == list(range(1, 13)) == sorted(TITLES)
for _n, _title in TITLES.items():
    _path, = CONTENT.glob(f"{_n:02d}-*/chapter.yaml")
    assert f"title: {_title}\n" in _path.read_text(encoding="utf-8").replace('"', ""), _n

# docs/plan/volumes/S14.md, Section 3.1, and the questions "Are you ready?" of the chapters: what a chapter uses.
USES = {3: [2], 5: [4], 6: [4], 7: [6], 8: [2], 9: [5, 6], 10: [9], 11: [3, 4], 12: [8, 9, 10, 11]}
PATHS = [("whole book", set(range(1, 13))), ("grade 7", {2, 3, 4}), ("why things melt", {1, 2, 4, 9, 10, 11, 12})]
LENT = {"why things melt": {3, 5, 6, 8}}                              # the text of the front matter names them
for _name, _path in PATHS:
    for _ch in _path:
        assert set(USES.get(_ch, [])) - _path <= LENT.get(_name, set()), (_name, _ch)


def materials():
    """{name: {chapter: amount in words}} of the home labs, from the attribute `materials` of each lab block."""
    out = {}
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for found in re.findall(r'^::: lab [^\n]*kind=home[^\n]*materials="([^"]*)"', path.read_text(encoding="utf-8"), re.MULTILINE):
            for part in found.split(", "):
                name, _, amount = part.partition(" ")
                out.setdefault(name, {})[int(path.parent.name[:2])] = amount
    return out


RED, GLASS, WATER, SKIN = "#B3261E", "#5A6470", tint("#5B8DB8", 0.7), "#F1D3B8"


def no(c, x, y, r=1.0):
    """The sign that forbids what stands under it."""
    c.circle((x, y), r, color=RED, width=1.8)
    u = r * math.cos(math.pi / 4)
    c.segment((x - u, y + u), (x + u, y - u), color=RED, width=1.8)


def child(c, x, y):
    c.circle((x, y + 0.42), 0.3, fill=SKIN, color=GLASS, width=1.2)
    c.polygon([(x - 0.2, y + 0.1), (x + 0.2, y + 0.1), (x + 0.32, y - 0.43), (x - 0.32, y - 0.43)], fill=WATER, color=GLASS, width=1.2)
    for s in (-1, 1):
        c.segment((x + s * 0.13, y - 0.43), (x + s * 0.13, y - 0.68), color=GLASS, width=1.6)
        c.segment((x + s * 0.22, y + 0.02), (x + s * 0.55, y + 0.17), color=GLASS, width=1.4)


def glasses(c, x, y):
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.62 - 0.5, y - 0.38, x + s * 0.62 + 0.5, y + 0.37, 0.25, fill=tint("#5B8DB8", 0.85), color=GLASS, width=1.5)
        c.path([(x + s * 1.12, y + 0.12), (x + s * 1.45, y + 0.27)], color=GLASS, width=1.5)
    c.segment((x - 0.12, y + 0.05), (x + 0.12, y + 0.05), color=GLASS, width=1.5)


def bottle(c, x, y, h=1.5):
    c.polygon([(x - 0.42, y), (x + 0.42, y), (x + 0.42, y + 0.65 * h), (x + 0.16, y + 0.8 * h), (x + 0.16, y + h), (x - 0.16, y + h),
               (x - 0.16, y + 0.8 * h), (x - 0.42, y + 0.65 * h)], fill="white", color=GLASS, width=1.2)


def flame(c, x, y):
    c.rounded_rect(x - 0.18, y - 0.75, x + 0.18, y - 0.05, 0.04, fill="white", color=GLASS, width=1.2)
    c.segment((x, y - 0.05), (x, y + 0.1), color=GLASS, width=1.2)
    c.polygon([(x, y + 0.75), (x + 0.2, y + 0.38), (x + 0.16, y + 0.14), (x, y + 0.06), (x - 0.16, y + 0.14), (x - 0.2, y + 0.38)], fill="#F59E0B", color="#B45309", width=0.9)


def sun(c, x, y, r=0.32):
    c.circle((x, y), r, fill="#FBBF24", color="#B45309", width=1.0)
    for k in range(12):
        a = math.pi * k / 6
        c.segment((x + 1.3 * r * math.cos(a), y + 1.3 * r * math.sin(a)), (x + 1.75 * r * math.cos(a), y + 1.75 * r * math.sin(a)), color="#B45309", width=1.2)


def drop(c, x, y, r, colour="#E0B040"):
    """A drop of oil."""
    pts = [(x, y + 1.9 * r)] + [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(30, -211, -12)]
    c.path(pts, closed=True, fill=colour, color="#8A5A12", width=0.8)


def cup(c, x, y, w=0.9, h=1.0):
    """An open cup with a spoon."""
    c.segment((x + 0.1, y + 0.2), (x + 0.45, y + 1.35 * h), color=GLASS, width=2.0)
    c.polygon([(x - 0.4 * w, y), (x + 0.4 * w, y), (x + 0.5 * w, y + h), (x - 0.5 * w, y + h)], fill="white", color=GLASS, width=1.3)
    c.polygon([(x - 0.4 * w, y), (x + 0.4 * w, y), (x + 0.46 * w, y + 0.6 * h), (x - 0.46 * w, y + 0.6 * h)], fill=WATER, color=GLASS, width=0.8)


__all__ = ["CONTENT", "GLASS", "LENT", "PARTS", "PATHS", "RED", "TITLES", "USES", "WATER", "bottle", "child", "cup", "drop", "flame", "glasses", "materials", "no", "sun"]
