"""Shared by the figures of the front matter of P7: the chapters, what each one uses, the ways through the book, and the things
of the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

from _p7 import CATION, COPPER, ELECTRON, GREY, OXIDIZED, REDUCED, STRUT, WATER, ZINC, page, tint

CONTENT = Path(__file__).resolve().parents[2] / "content" / "P7-electrochemistry"
W = 13.46                                # the width of a page across the text, in centimetres

PARTS = [("The voltage at rest", (1, 2, 3, 4, 5, 6)), ("Currents", (7, 8, 9, 10, 11)), ("Metals, batteries and the zero", (12, 13, 14))]
TITLES = {1: "Can Water Carry a Current?", 2: "Where the Voltage Sits", 3: "Ions Are Never Alone", 4: "The Thin Layer", 5: "The Nernst Equation",
          6: "A Voltmeter That Measures Entropy", 7: "How Fast Does an Electron Cross?", 8: "Walls That Choose", 9: "The Way to the Electrode",
          10: "The Curve With Two Peaks", 11: "Listening to an Electrode", 12: "Rust and Its Map", 13: "Boxes of Charge", 14: "The Absolute Question"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)
for _n, _title in TITLES.items():
    _index = next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8")
    assert _title in re.search(r"^title: (.*)$", _index, re.MULTILINE)[1], _title

# docs/plan/volumes/P7.md, Section 3.1: what a chapter uses, and the ways through the volume.
USES = {2: (1,), 3: (2,), 4: (3,), 5: (2, 3), 6: (5,), 7: (5,), 8: (5,), 9: (7,), 10: (9,), 11: (4, 9), 12: (5, 7), 13: (7, 9, 11), 14: (2,)}
PATHS = [("all", set(range(1, 15))), ("batteries", {1, 2, 5, 6, 7, 9, 11, 13}), ("metals", {2, 5, 7, 9, 12}), ("biology", {1, 2, 3, 5, 8})]
LENT = {"batteries": {3, 4}, "metals": {1, 3}}                                   # small things; the text of the front matter says so
for _name, _path in PATHS:
    for _n in _path:
        assert set(USES.get(_n, ())) - _path <= LENT.get(_name, set()), (_name, _n)


def materials():
    """{name: set of chapters} of the home labs, from the attribute `materials` of each lab block; "meter" where the kit is electric."""
    out = {}
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            found = re.search(r'materials="([^"]*)"', line)
            if "kind=home" in line and found:
                chapter = int(path.parent.name[:2])
                for part in found[1].split(", "):
                    out.setdefault(part.split(" ")[0], set()).add(chapter)
                if "electric" in re.search(r"kit=(\S+)", line)[1].split(","):
                    out.setdefault("meter", set()).add(chapter)
    return out


__all__ = ["CATION", "CONTENT", "COPPER", "ELECTRON", "GREY", "LENT", "OXIDIZED", "PARTS", "PATHS", "REDUCED", "STRUT", "TITLES", "USES", "W", "WATER", "ZINC",
           "materials", "page", "tint"]
