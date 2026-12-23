"""Shared by the figures of the front and the back matter of S13: the chapters and what each one uses, the things of the home
labs, the coin on the table, and small icons for the safety page.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import functools
import math
import re
from pathlib import Path

import yaml
from chb.figlib import tint

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content" / "S13-atoms-and-the-periodic-table"

PARTS = [("What an atom is made of", [1, 2, 3, 4]), ("The electrons", [5, 6, 7]), ("The table", [8, 9, 10, 11]), ("The nucleus again", [12])]
TITLES = {1: "Smaller Than an Atom", 2: "The Shell That Came Back", 3: "The Number That Names", 4: "Atoms on a Scale", 5: "Colours in a Flame",
          6: "Tearing Off Electrons", 7: "Rooms and Floors", 8: "Mendeleev's Cards", 9: "Moseley's Straight Line", 10: "Trends You Can Explain",
          11: "Families", 12: "Unstable Hearts"}
assert [n for _, chs in PARTS for n in chs] == list(range(1, 13)) == sorted(TITLES)

# docs/plan/volumes/S13.md, Section 3.1: what a chapter uses.
USES = {2: [1], 3: [2], 4: [3], 6: [5], 7: [6], 9: [3, 8], 10: [7, 9], 11: [10], 12: [3]}
PATHS = [("whole book", set(range(1, 13))), ("in short", {2, 3, 8}), ("table first", {3, 4, 6, 7, 8, 9, 10, 11})]
PART_OF = {"in short": {6}}                                          # Section 6.3 only
LENT = {"in short": {1}, "table first": {2, 5}}                      # the text of the front matter names them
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


@functools.cache
def _elements():
    return {r["symbol"]: r for r in yaml.safe_load((ROOT / "elements.yaml").read_text(encoding="utf-8"))}


def weight(symbol):
    """The relative atomic mass as elements.yaml prints it, with its zeros."""
    return _elements()[symbol]["weight"]["abridged"]


CORES = {"He": {1: 2}, "Ne": {1: 2, 2: 8}, "Ar": {1: 2, 2: 8, 3: 8}, "Kr": {1: 2, 2: 8, 3: 18, 4: 8}}


def rings(symbol):
    """The number of electrons in each shell of an atom, from the inside out, from its configuration in elements.yaml."""
    out = {}
    for core, n, k in re.findall(r"\[(\w+)\]|(\d)[spdf](\d+)", _elements()[symbol]["configuration"]):
        if core:
            out.update(CORES[core])
        else:
            out[int(n)] = out.get(int(n), 0) + int(k)
    return [out[n] for n in sorted(out)]


def coin(c, x, y, r, words="?"):
    """A coin that lies on a cell of the table."""
    c.circle((x + 0.05, y - 0.06), r, fill="#9CA3AF", color=None)
    c.circle((x, y), r, fill="#E8B04A", color="#8A5A12", width=1.4)
    c.circle((x, y), 0.85 * r, color="#8A5A12", width=0.6)
    if words:
        c.text((x, y), words, size="large", gap=0)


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


__all__ = ["CONTENT", "GLASS", "LENT", "PARTS", "PART_OF", "PATHS", "RED", "TITLES", "USES", "WATER", "bottle", "child", "coin", "flame", "glasses", "materials",
           "no", "rings", "sun", "weight"]
