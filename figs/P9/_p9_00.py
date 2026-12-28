"""Shared by the figures of the front matter of P9: the chapters, what each one uses, the ways through the book, a plain table and the things of the labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import re
from pathlib import Path

from _p9_jab import light, state, turn
from _p9_mea import (
    BACK,
    BAD,
    DONE,
    FILL,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    PALE,
    STAR,
    Plot,
    ball,
    card,
    figure,
    lines,
    math,
    np,
    page,
    star,
    tint,
    wavy,
    way,
    words,
)

SHINE = "#6D28D9"                        # the photon that goes in
CONTENT = Path(__file__).resolve().parents[2] / "content" / "P9-photochemistry"
PARTS = [("I  The map after the flash", (1, 2, 3, 4)), ("II  Counting what light does", (5, 6, 7)), ("III  New molecules for a moment", (8, 9, 10, 11)), ("IV  Light in the world", (12, 13, 14))]
TITLES = {1: "The Meal of Light", 2: "A Map After the Flash", 3: "The Glow", 4: "Forbidden Afterglow", 5: "Counting Photons", 6: "Putting Out the Light", 7: "Energy That Jumps",
          8: "Excited Molecules Are New Molecules", 9: "Bonds That Turn", 10: "Bonds That Break", 11: "Rings from Light", 12: "Air in the Sun", 13: "Light as a Tool", 14: "The Green Machine"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)
for _n, _title in TITLES.items():        # the names are those of the chapters
    _text = next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8")
    assert re.search(rf'^title: "?{re.escape(_title)}"?$', _text, re.MULTILINE), _title

# docs/plan/volumes/P9.md, Section 3.1: what a chapter uses, and the ways through the volume. Chapter 14 has two borrowed sections on the last way.
USES = {2: (1,), 3: (2,), 4: (2,), 6: (2,), 7: (2,), 8: (3,), 9: (2,), 10: (5,), 11: (9,), 12: (5,), 13: (5, 7, 8), 14: (2, 5, 7, 8)}
PATHS = [("all", set(range(1, 15))), ("back", {1, 2, 3, 4, 6, 7}), ("bonds", {1, 2, 3, 5, 8, 9, 10, 11, 13}), ("outdoors", {1, 2, 5, 10, 12, 14})]
BORROWED = {7: "7.2", 8: "8.4"}


def materials():
    """{name: set of chapters} of the labs at home, from the attribute `materials` of each lab block, and the set of these chapters."""
    out, labs = {}, set()
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            if "kind=home" not in line:
                continue
            chapter = int(path.parent.name[:2])
            labs.add(chapter)
            for part in re.search(r'materials="([^"]*)"', line)[1].split(", "):
                out.setdefault(part.split(" ")[0], set()).add(chapter)
    return out, labs


def table(c, xs, y, head, rows, step=0.42, right=13.3, left=0.05):
    """A plain table: the head in grey, a pale band behind each second row, and the left ends of the columns in xs."""
    for x, t in zip(xs, head, strict=True):
        words(c, x, y, t, pos="right", color=GREY)
    for k, row in enumerate(rows):
        yy = y - step * (k + 1.1)
        if k % 2 == 0:
            c.polygon([(left, yy - step / 2), (right, yy - step / 2), (right, yy + step / 2), (left, yy + step / 2)], fill=tint(GLOW, 0.92), color=None)
        for x, t in zip(xs, row, strict=True):
            words(c, x, yy, t, pos="right")


__all__ = [
    "BACK", "BAD", "BORROWED", "DONE", "FILL", "FULL", "GLOW", "GREY", "HEAT", "INK", "PALE", "PARTS", "PATHS", "SHINE", "STAR", "TITLES", "USES", "Plot", "ball", "card", "figure", "light",
    "lines", "materials", "math", "np", "page", "star", "state", "table", "tint", "turn", "wavy", "way", "words",
]
