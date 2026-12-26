"""Shared by the figures of the front and the back matter of S15: the chapters and what each one uses, and the things of the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content" / "S15-moles-and-equations"

PARTS = [("Count by weight", [1, 2, 3, 4]), ("Formula and equation", [5, 6, 7, 8]), ("Water, gas, honest numbers", [9, 10, 11, 12])]
TITLES = {1: "Counting by Weighing", 2: "The Chemist's Dozen", 3: "From Table to Balance", 4: "The Quarrel at Karlsruhe", 5: "Percent and Formula",
          6: "Reading an Equation Aloud", 7: "The First to Run Out", 8: "Never All of It", 9: "Moles in Water", 10: "Moles of Gas",
          11: "Counting with a Burette", 12: "Honest Numbers"}
assert [n for _, chs in PARTS for n in chs] == list(range(1, 13)) == sorted(TITLES)
for _n, _title in TITLES.items():
    _path, = CONTENT.glob(f"{_n:02d}-*/chapter.yaml")
    assert f"title: {_title}\n" in _path.read_text(encoding="utf-8").replace('"', ""), _n

# docs/plan/volumes/S15.md, Section 3.1, and the questions "Are you ready?" of the chapters: what a chapter uses.
USES = {2: [1], 3: [2], 4: [3], 5: [3], 6: [3], 7: [6], 8: [6, 7], 9: [3], 10: [4, 6], 11: [7, 9], 12: [1, 6]}
PATHS = [("whole book", set(range(1, 13))), ("short way", set(range(1, 13)) - {11}), ("one evening", {1, 2, 3, 6})]
for _name, _path in PATHS:
    for _ch in _path:
        assert set(USES.get(_ch, [])) <= _path, (_name, _ch)


def materials():
    """{name: {chapter: amount in words}} of the home labs, from the attribute `materials` of each lab block."""
    out = {}
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for found in re.findall(r'^:::+ lab [^\n]*kind=home[^\n]*materials="([^"]*)"', path.read_text(encoding="utf-8"), re.MULTILINE):
            for part in found.split(", "):
                name, _, amount = part.partition(" ")
                out.setdefault(name, {})[int(path.parent.name[:2])] = amount
    assert {ch for uses in out.values() for ch in uses} == set(TITLES)      # one home lab in each chapter
    return out


__all__ = ["CONTENT", "PARTS", "PATHS", "TITLES", "USES", "materials"]
