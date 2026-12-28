"""Shared by the figures of the front matter of P6: the chapters, what each one uses, the ways through the book, and the
things of the home labs. The things are read from the lab blocks of the chapters."""

import re
from pathlib import Path

CONTENT = Path(__file__).resolve().parents[2] / "content" / "P6-statistical-thermodynamics"
W = 13.46                                # the width of a page across the text, in centimetres

PARTS = [("Counting", (1, 2, 3)), ("Gases", (4, 5, 6, 7)), ("Crystals", (8, 9)), ("Crowds that push and pull", (10, 11, 12, 13)), ("Rates", (14,))]
TITLES = {1: "Why Do Big Numbers Behave?", 2: "The Boltzmann Factor", 3: "One Sum That Knows Everything", 4: "A Gas from Its Mass",
          5: "Spinning and Shaking", 6: "The Two Hydrogens", 7: "Equilibrium from Spectra", 8: "Solids That Go Quiet", 9: "Leftover Entropy",
          10: "When Molecules Feel Each Other", 11: "The Structure of a Liquid", 12: "Ups and Downs", 13: "Neighbours on a Grid", 14: "Rates from Counting"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)
for _n, _title in TITLES.items():
    _text = next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8")
    assert f"title: {_title}\n" in _text, (_n, _title)

# docs/plan/volumes/P6.md, Section 3.1: what a chapter uses, and the ways through the volume. Chapter 9 points back to 5 and not to 8.
USES = {2: (1,), 3: (2,), 4: (3,), 5: (4,), 6: (5,), 7: (5, 6), 8: (5,), 9: (5,), 10: (4,), 11: (10,), 12: (3,), 13: (3,), 14: (7,)}
PATHS = [("all", set(range(1, 15))), ("program", {1, 2, 3, 4, 5, 7, 14}), ("cold", {1, 2, 3, 4, 5, 8, 9, 13}), ("liquid", {1, 2, 3, 4, 10, 11, 12, 13})]
LENT = {"program": {6}}                                                         # the text of the front matter names it
for _name, _path in PATHS:
    for _n in _path:
        assert set(USES.get(_n, ())) - _path <= LENT.get(_name, set()), (_name, _n)


def materials():
    """{name: set of chapters} of the home labs, from the attribute `materials` of each lab block."""
    out = {}
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            found = re.search(r'materials="([^"]*)"', line)
            if "kind=home" in line and found:
                for part in found[1].split(", "):
                    out.setdefault(part.split(" ")[0], set()).add(int(path.parent.name[:2]))
    return out


__all__ = ["CONTENT", "PARTS", "PATHS", "TITLES", "USES", "W", "materials"]
