"""P1, How to use this book, fig:p1-chapter-graph. The fourteen chapters, what each one uses, and three reading paths.

The uses are those of docs/plan/volumes/P1.md, section 3. Each chapter uses the one before it, apart from 4 and 13. An arc joins
a chapter to a later one that also uses it. The program tests that each path holds what its chapters use, with the exceptions
that the text names."""

import math

from _p1_00 import PARTS, TITLES

from chb.figlib import FULL, figure

USES = {2: [1], 3: [2], 4: [1, 2], 5: [4], 6: [5], 7: [6], 8: [7], 9: [8], 10: [9], 11: [10], 12: [6, 11], 13: [2], 14: [9, 11, 13]}
FULLDOT, RING = 2, 1
PATHS = [("full", {n: FULLDOT for n in range(1, 15)}),
         ("P2 soon", {**{n: FULLDOT for n in (2, 3, 8, 9, 10, 11, 13, 14)}, **{n: RING for n in (4, 5, 6, 7)}}),
         ("atoms", {n: FULLDOT for n in (1, 4, 5, 6, 7, 8, 12)})]
LENT = {"P2 soon": {1}, "atoms": {2, 11}}       # what the text tells the reader to look up on the way
for name, path in PATHS:
    for ch in path:
        assert set(USES.get(ch, [])) - set(path) <= LENT.get(name, set()), (name, ch)

ROW, GAP = 0.52, 0.16
Y, HEAD, y = {}, {}, 0.0
for title, chs in PARTS:
    y -= GAP
    HEAD[title] = y
    y -= ROW
    for n in chs:
        Y[n] = y
        y -= ROW
COLS = [9.0, 10.5, 12.0]

ALT = ("A list of the fourteen chapters in four parts, with a dot for each one. Arcs on the left join a chapter to the later "
       "chapters that use it. Chapter 2 has the longest arc, to the gases of Chapter 13. Three columns on the right mark three "
       "reading paths: all chapters, the short way to volume P2, and the atoms only.")


@figure("p1-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map", alt=ALT)
def graph(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), title, pos="right", color="accent", gap=0)
    for (name, _), x in zip(PATHS, COLS, strict=True):
        c.text((x, HEAD[PARTS[0][0]] + 0.1), name, size="small")
    for n, before in USES.items():
        for u in before:
            if u == n - 1:
                continue
            a, b = Y[u], Y[n]
            bow = 0.24 * (n - u)
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30))
                    for k in range(31)], color="muted", width=0.6)
    for n in range(1, 15):
        if n - 1 in USES.get(n, []):
            c.segment((0.1, Y[n - 1]), (0.1, Y[n]), color="muted", width=0.6)
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), f"{n}  {TITLES[n]}", pos="right", gap=0)
        for (_, path), x in zip(PATHS, COLS, strict=True):
            mark = path.get(n)
            if mark:
                c.point((x, Y[n]), color="accent", r=2.2, hollow=mark == RING)
            else:
                c.point((x, Y[n]), color="light", r=0.9)
    c.view(-2.9, 13.0, y + 0.2, 0.25)
