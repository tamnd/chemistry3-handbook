"""Shared by the figures of the front matter of M3: the chapters, what each one uses, the ways through the book, a plain table and
the things of the labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

from _m3 import (
    CERAMIC,
    GREY,
    LINE,
    METAL,
    POLYMER,
    PULL,
    RIGHT,
    STRUT,
    WRONG,
    page,
    tint,
    words,
)
from chb.figlib import FULL, figure

CONTENT = Path(__file__).resolve().parents[2] / "content" / "M3-materials-chemistry"
PARTS = [("I  The subject and how one looks at it", (1, 2, 3)), ("II  Things that carry", (4, 5)), ("III  Things that answer", (6, 7, 8, 9, 10)), ("IV  Routes and partners", (11, 12)),
         ("V  Failing and lasting", (13, 14))]
TITLES = {1: "A Phone in Pieces", 2: "Structure at Six Scales", 3: "How to Look Inside", 4: "Strong, Stiff and Tough", 5: "Choosing by Numbers", 6: "Conductors and Gaps",
          7: "Materials that Answer to a Field", 8: "Magnets", 9: "Light in Solids", 10: "Heat", 11: "Making It", 12: "Joining Unlike Things", 13: "How Things Fail", 14: "The Whole Life"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)
for _n, _title in TITLES.items():        # the names are those of the chapters
    _text = next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8")
    assert re.search(rf'^title: "?{re.escape(_title)}"?$', _text, re.MULTILINE), _title

# docs/plan/volumes/M3.md, Section 3: what a chapter uses, and the ways through the volume.
USES = {5: (1, 4), 11: (2,), 12: (4,), 13: (4,), 14: (5,)}
PATHS = [("all", set(range(1, 15))), ("carry", {1, 2, 4, 5, 12, 13}), ("answer", {1, 6, 7, 8, 9, 10}), ("making", {1, 2, 3, 11, 13, 14})]
WINDOW = "lab:lum-a-window-in-paper"     # an activity by its kind, but with water and oil on the table


def materials():
    """{name: set of chapters} of the labs with things, from the attribute `materials` of each lab block, and the set of these chapters."""
    out, labs = {}, set()
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            if "kind=home" not in line and WINDOW not in line:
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
            c.polygon([(left, yy - step / 2), (right, yy - step / 2), (right, yy + step / 2), (left, yy + step / 2)], fill=tint(PULL, 0.92), color=None)
        for x, t in zip(xs, row, strict=True):
            c.text((x, yy), t if t.startswith("$") else STRUT + t, pos="right", gap=0)


__all__ = ["CERAMIC", "FULL", "GREY", "LINE", "METAL", "PARTS", "PATHS", "POLYMER", "PULL", "RIGHT", "STRUT", "TITLES", "USES", "WRONG", "figure", "materials", "page", "table", "tint", "words"]
