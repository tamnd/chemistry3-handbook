"""Shared by the figures of the front matter of T6: the chapters, what each one uses, the ways through the book, the vessels at two chances, a
plain table and the things of the home labs.

The things are read from the lab blocks of the chapters, so the picture of the kit cannot promise another list."""

import math
import re
from pathlib import Path

from _t6 import STRUT, TANK, root, simpson, tint

CONTENT = Path(__file__).resolve().parents[2] / "content" / "T6-chemical-reaction-engineering"
PARTS = [("Ideal reactors", (1, 2, 3)), ("Heat", (4, 5, 6)), ("Real vessels", (7, 8)), ("Solids and phases", (9, 10, 11, 12, 13))]
TITLES = {1: "Tank or Tube", 2: "Rate from Data", 3: "Many Tanks, Many Reactions", 4: "Reactors with Heat", 5: "Two Steady States", 6: "Runaway",
          7: "Residence Time", 8: "Mixing Models", 9: "Inside a Pellet", 10: "Outside a Pellet", 11: "Packed, Fluid and Trickle Beds", 12: "Gas and Liquid",
          13: "Reactors that Forget"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 14)) == sorted(TITLES)
for _n, _title in TITLES.items():        # the names are those of the chapters
    _text = next(CONTENT.glob(f"{_n:02d}-*/index.md")).read_text(encoding="utf-8")
    assert re.search(rf'^title: "?{re.escape(_title)}"?$', _text, re.MULTILINE), _title

# docs/plan/volumes/T6.md, Section 3: what a chapter uses, and the ways through the volume.
USES = {2: (1,), 3: (2,), 4: (1,), 5: (4,), 6: (5,), 7: (1,), 8: (7,), 9: (2,), 10: (9,), 11: (10,), 12: (10,), 13: (9,)}
PATHS = [("all", set(range(1, 14))), ("tracer", {1, 7, 8}), ("grain", {1, 2, 9, 10, 11, 13}), ("heat", {1, 4, 5, 6, 11})]
PARTLY = {("heat", 11)}                  # one section is enough: the hot spot, 11.4
SKIPS = {("heat", 11, 10)}
for _name, _path in PATHS:
    for _n in _path:
        for _u in USES.get(_n, ()):
            assert _u in _path or (_name, _n, _u) in SKIPS, (_name, _n, _u)


def tanks(n, chances=2.0):
    return 1 - (1 + chances / n) ** -n


def looped(r, chances=2.0):
    """A tube with a loop that brings back r litres for each litre that leaves, by the balance at the door."""
    left = math.exp(-chances / (1 + r))                  # the share of A that one pass leaves
    return root(lambda x: (1 - (r * (1 - x)) / (1 + r) * left - left / (1 + r)) - x, 0, 1)


def layered(chances=2.0):
    """A thin pipe whose middle is twice as fast as its mean: E = 1/(2 t^3) from t = 1/2 on, in times of the mean. With u = 1/t the sum is short."""
    return 1 - simpson(lambda u: u / 2 * math.exp(-chances / u) if u else 0.0, 0, 2)


ONE_TEST = [("a tank with a fifth of its room dead", 1 - 1 / (1 + 1.6), "8", "real"), ("a tank, a tenth runs past it", 0.9 * (1 - 1 / (1 + 2 / 0.9)), "8", "real"),
            ("one stirred tank", tanks(1), "1", "tank"), ("a tube, ten litres go round for one", looped(10), "3", "tube"),
            ("a tube, one litre goes round for one", looped(1), "3", "tube"), ("two tanks in a row", tanks(2), "3", "tank"),
            ("a thin pipe with layers", layered(), "7", "real"), ("three tanks", tanks(3), "3", "tank"), ("five tanks", tanks(5), "3", "tank"),
            ("ten tanks", tanks(10), "3", "tank"), ("a tube or a batch", 1 - math.exp(-2), "1", "tube")]
PRINTED = (0.615, 0.621, 0.667, 0.687, 0.775, 0.750, 0.781, 0.784, 0.814, 0.8385, 0.865)
for (_say, _x, _, _), _p in zip(ONE_TEST, PRINTED, strict=True):   # as the chapters print them
    assert abs(_x - _p) < 0.0006, (_say, _x, _p)
ONE_TEST.sort(key=lambda row: row[1])


def materials():
    """[(chapter, id, {thing: how much})] of the home labs, from the attribute `materials` of each lab block."""
    out = []
    for path in sorted(CONTENT.glob("[0-9][0-9]-*/*.md")):
        for line in re.findall(r"^:::+ lab [^\n]*", path.read_text(encoding="utf-8"), re.MULTILINE):
            if "kind=home" in line:
                found = re.search(r'materials="([^"]*)"', line)
                out.append((int(path.parent.name[:2]), re.search(r"lab:([a-z-]+)", line)[1], dict((part + " ").split(" ", 1) for part in found[1].split(", "))))
    return out


def table(c, xs, y, head, rows, step=0.42, right=13.3, left=0.05):
    """A plain table: the head in grey, a pale band behind each second row, and the left ends of the columns in xs."""
    for x, t in zip(xs, head, strict=True):
        c.text((x, y), STRUT + t, pos="right", color="mutedtext", gap=0)
    for k, row in enumerate(rows):
        yy = y - step * (k + 1.1)
        if k % 2 == 0:
            c.polygon([(left, yy - step / 2), (right, yy - step / 2), (right, yy + step / 2), (left, yy + step / 2)], fill=tint(TANK, 0.93), color=None)
        for x, t in zip(xs, row, strict=True):
            c.text((x, yy), t if t.startswith("$") else STRUT + t, pos="right", gap=0)


__all__ = ["ONE_TEST", "PARTLY", "PARTS", "PATHS", "TITLES", "USES", "materials", "table"]
