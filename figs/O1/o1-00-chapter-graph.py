"""O1, How to use this book, fig:o1-chapter-graph. The fourteen chapters, what each one uses, and three reading paths.

The uses are those of docs/plan/volumes/O1.md, section 3, with the links that the text of the chapters makes. The program tests that
each path holds what its chapters use, with the exceptions that the text names."""

import math

from _o1 import STRUT
from _o1_00 import PARTS, TITLES, USES

from chb.figlib import FULL, figure

FULLDOT, RING = 2, 1
BACK = (4, 7, 8, 9, 14)
PATHS = [("all of it", {n: FULLDOT for n in range(1, 15)}),
         ("biology soon", {n: FULLDOT for n in (2, 3, 4, 6, 7, 8, 13)}),
         ("back again", {n: FULLDOT if n in BACK else RING for n in range(1, 15)})]
LENT = {"biology soon": {1, 5, 10}}              # what the text tells the reader to look up on the way
for name, path in PATHS:
    for ch in path:
        assert set(USES.get(ch, [])) - set(path) <= LENT.get(name, set()), (name, ch)

OFTEN = {u: sum(u in b for b in USES.values()) for u in TITLES}
assert [u for u, k in OFTEN.items() if k >= max(OFTEN.values())] == [7, 10] and OFTEN[7] == 4

ROW, GAP = 0.52, 0.16
Y, HEAD, y = {}, {}, 0.0
for title, chs in PARTS:
    y -= GAP
    HEAD[title] = y
    y -= ROW
    for n in chs:
        Y[n] = y
        y -= ROW
COLS = [7.6, 9.8, 12.0]


@figure("o1-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A list of the fourteen chapters in three parts, with a dot for each one. Arcs on the left join a chapter to the later "
            "chapters that use it. Chapters 7 and 10 serve four later chapters each, more than any other. Three columns on the right mark three reading paths. "
            "All of it has fourteen full dots. Biology soon has 2, 3, 4, 6, 7, 8 and 13. Back again has 4, 7, 8, 9 and 14, and rings "
            "for the rest.")
def graph(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", color="accent", gap=0)
    for (name, _), x in zip(PATHS, COLS, strict=True):
        c.text((x, HEAD[PARTS[0][0]] ), STRUT + name, size="small")
    for n, before in USES.items():
        for u in before:
            if u == n - 1:
                continue
            a, b = Y[u], Y[n]
            bow = 0.3 * (n - u)
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30))
                    for k in range(31)], color="muted", width=0.6)
    for n in range(1, 15):
        if n - 1 in USES.get(n, []):
            c.segment((0.1, Y[n - 1]), (0.1, Y[n]), color="muted", width=0.6)
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), f"{STRUT}{n}  {TITLES[n]}", pos="right", gap=0)
        for (_, path), x in zip(PATHS, COLS, strict=True):
            mark = path.get(n)
            if mark:
                c.point((x, Y[n]), color="accent", r=2.2, hollow=mark == RING)
            else:
                c.point((x, Y[n]), color="light", r=0.9)
    c.view(-2.3, 13.2, y + 0.2, 0.25)
