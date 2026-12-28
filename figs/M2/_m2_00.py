"""Shared by the figures of the front matter of M2: the chapters, what each one uses, the ways through the book, a plain table and
the things of the labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

from _m2 import CUBE, GREY, ONE, RIGHT, STRUT, THREE, TWO, WRONG, Scene, box, cells, lines, page, salt_sites, tint, words

from chb.figlib import FULL, figure

CONTENT = Path(__file__).resolve().parents[2] / "content" / "M2-solid-state-chemistry"
PARTS = [("I  The pattern", (1, 2)), ("II  Balls and what sits between them", (3, 4, 5, 6)), ("III  Electrons in a crystal", (7, 8)), ("IV  What is missing", (9, 10, 11)),
         ("V  Making and changing", (12, 13, 14))]
TITLES = {1: "Cubes from a Salt Shaker", 2: "Which Patterns Can Repeat", 3: "Stacking Oranges", 4: "Filling the Holes", 5: "Reading a Structure",
          6: "What Holds Salt Together", 7: "From Molecule to Band", 8: "Metal, Semiconductor, Insulator", 9: "What Is Missing", 10: "Formulas that Are Not Whole",
          11: "Ions that Walk", 12: "Making Solids", 13: "Perovskite and Spinel", 14: "Solids that Change"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)
for _n, _title in TITLES.items():        # the names are those of the chapters
    if not list(CONTENT.glob(f"{_n:02d}-*/index.md")):
        continue
    _text = next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8")
    assert re.search(rf'^title: "?{re.escape(_title)}"?$', _text, re.MULTILINE), _title

# docs/plan/volumes/M2.md, Section 3: what a chapter uses, and the ways through the volume.
USES = {4: (3,), 5: (1,), 6: (4,), 8: (7,), 10: (9,), 11: (9,), 12: (11,), 13: (4,), 14: (4,)}
PATHS = [("all", set(range(1, 15))), ("structures", {1, 2, 3, 4, 5, 13, 14}), ("electrons", {1, 7, 8, 13}), ("faults", {1, 4, 9, 10, 11, 12})]


def materials():
    """{name: set of chapters} of the labs with things, from the attribute `materials` of each lab block, and the set of these chapters."""
    out, labs = {}, set()
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            if "kind=home" not in line and "multimeter" not in line:
                continue
            chapter = int(path.parent.name[:2])
            labs.add(chapter)
            found = re.search(r'materials="([^"]*)"', line)
            for part in found[1].split(", ") if found else ():
                out.setdefault(part.split(" ")[0], set()).add(chapter)
    return out, labs


def table(c, xs, y, head, rows, step=0.42, right=13.3, left=0.05):
    """A plain table: the head in grey, a pale band behind each second row, and the left ends of the columns in xs."""
    for x, t in zip(xs, head, strict=True):
        c.text((x, y), STRUT + t, pos="right", color="muted", gap=0)
    for k, row in enumerate(rows):
        yy = y - step * (k + 1.1)
        if k % 2 == 0:
            c.polygon([(left, yy - step / 2), (right, yy - step / 2), (right, yy + step / 2), (left, yy + step / 2)], fill=tint(ONE, 0.92), color=None)
        for x, t in zip(xs, row, strict=True):
            c.text((x, yy), t if t.startswith("$") else STRUT + t, pos="right", gap=0)


__all__ = ["CUBE", "FULL", "GREY", "ONE", "PARTS", "PATHS", "RIGHT", "STRUT", "THREE", "TITLES", "TWO", "USES", "WRONG", "Scene", "box", "cells", "figure", "lines",
           "materials", "page", "salt_sites", "table", "tint", "words"]
