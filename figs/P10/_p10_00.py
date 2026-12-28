"""Shared by the figures of the front matter of P10: the chapters, what each one uses, the ways through the book, a plain table and the things of the labs.

The things are read from the lab blocks of the chapters, so that the picture of the kit cannot promise another list."""

import re
from pathlib import Path

from _p10_clk import (
    ALPHA,
    BACK,
    BETA,
    CAPTURE,
    DAUGHTER,
    FILL,
    FULL,
    GAMMA,
    GREY,
    INK,
    MOTHER,
    PALE,
    Plot,
    W,
    atom,
    card,
    figure,
    left,
    lines,
    math,
    np,
    page,
    rect,
    tint,
    way,
    words,
)
from _p10_clk import table as rows_of

CONTENT = Path(__file__).resolve().parents[2] / "content" / "P10-nuclear-and-radiochemistry"
PARTS = [("I  The clock in the atom", (1, 2, 3, 4)), ("II  What rays do", (5, 6)), ("III  Dates and traces", (7, 8, 9, 10)), ("IV  Heavy nuclei and people", (11, 12, 13, 14))]
TITLES = {1: "The Fogged Plate", 2: "Which Nuclei Last?", 3: "A Clock with No Winding", 4: "How Sure Is a Count?", 5: "Rays Meet Matter", 6: "What a Dose Means", 7: "Reading Old Things",
          8: "Chemistry with Invisible Amounts", 9: "Follow the Atom", 10: "Making Nuclei", 11: "Splitting", 12: "The Edge of the Table", 13: "Seeing and Healing", 14: "After the Accident"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)
for _n, _title in TITLES.items():        # the names are those of the chapters
    _text = next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8")
    assert re.search(rf'^title: "?{re.escape(_title)}"?$', _text, re.MULTILINE), _title

# docs/plan/volumes/P10.md, Section 3.1: what a chapter uses, and the ways through the volume.
USES = {6: (5,), 7: (3, 4), 8: (3,), 9: (3,), 10: (3,), 11: (2, 8), 12: (4, 8), 13: (5, 6, 10), 14: (6, 11)}
PATHS = [("all", set(range(1, 15))), ("clocks", {1, 3, 4, 7}), ("news", {1, 3, 5, 6, 14}), ("traces", {1, 3, 4, 8, 9, 10, 12, 13})]


def materials():
    """[(chapter, label, {thing: pieces})] of the labs on paper, in the order of the book, from the attribute `materials` of each lab block."""
    out = []
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            if re.search(r"kind=(home|activity)\b", line):
                things = dict(part.rsplit(" ", 2)[:2] for part in re.search(r'materials="([^"]*)"', line)[1].split(", "))
                out.append((int(path.parent.name[:2]), line.split()[2], {k: int(v) for k, v in things.items()}))
    return out


def table(c, xs, y, head, rows, step=0.42, right=13.3, left=0.05):
    """A plain table: the head in grey, a pale band behind each second row, and the left ends of the columns in xs."""
    for x, t in zip(xs, head, strict=True):
        words(c, x, y, t, pos="right", color=GREY)
    for k, row in enumerate(rows):
        yy = y - step * (k + 1.1)
        if k % 2 == 0:
            c.polygon([(left, yy - step / 2), (right, yy - step / 2), (right, yy + step / 2), (left, yy + step / 2)], fill=tint(MOTHER, 0.92), color=None)
        for x, t in zip(xs, row, strict=True):
            words(c, x, yy, t, pos="right")


__all__ = [
    "ALPHA", "BACK", "BETA", "CAPTURE", "DAUGHTER", "FILL", "FULL", "GAMMA", "GREY", "INK", "MOTHER", "PALE", "PARTS", "PATHS", "TITLES", "USES", "Plot", "W", "atom", "card", "figure", "left",
    "lines", "materials", "math", "np", "page", "rect", "rows_of", "table", "tint", "way", "words",
]
