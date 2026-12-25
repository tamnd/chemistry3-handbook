"""Shared by the figures of the front and back matter of T1: the chapters, what each one uses, the ways through the book, and the
things of the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

CONTENT = Path(__file__).resolve().parents[2] / "content" / "T1-chemical-engineering-principles"

PARTS = [("What goes in comes out", (1, 2, 3, 4, 5)), ("Gases and liquids", (6, 7)), ("Energy and time", (8, 9, 10)), ("The whole plant", (11, 12))]
TITLES = {1: "Reading a Plant", 2: "Units, Flow and Composition", 3: "The Balance", 4: "Balances with Reactions", 5: "Recycle, Bypass and Purge",
          6: "Gases, Liquids and Vapour Pressure", 7: "Two Phases in One Tank", 8: "Energy in a Flow", 9: "Energy with Reactions",
          10: "Balances in Time", 11: "The Whole Flow Sheet", 12: "What Does It Cost?"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 13)) == sorted(TITLES)
for _n, _title in TITLES.items():        # the names are those of the chapters
    assert f"title: {_title}\n" in next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8"), _title

# docs/plan/volumes/T1.md, Section 3.1: what a chapter uses, and the ways through the volume.
USES = {2: (1,), 3: (2,), 4: (3,), 5: (4,), 6: (2, 3), 7: (3, 6), 8: (3,), 9: (4, 8), 10: (3,), 11: (5,), 12: (5, 9)}
PATHS = [("all", set(range(1, 13))), ("reports", {1, 2, 3, 6, 8, 12}), ("earth", {1, 2, 3, 4, 6, 10})]
PARTLY = {("reports", 6), ("reports", 12), ("earth", 1)}   # a part of the chapter is enough on this way: 6.3, all but 12.4, 1.4
for _name, _path in PATHS:
    for _n in _path:
        assert (_name, _n) in PARTLY or set(USES.get(_n, ())) <= _path, (_name, _n)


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


__all__ = ["CONTENT", "PARTLY", "PARTS", "PATHS", "TITLES", "USES", "materials"]
