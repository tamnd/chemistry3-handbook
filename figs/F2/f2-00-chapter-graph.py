"""F2, How to use this book, fig:f2-chapter-graph. The fourteen chapters, what each one uses, and three reading ways.

The ways are those of docs/plan/volumes/F2.md, section 3.1. An arc joins a chapter to a later one that uses it. The program tests that
each way holds what its chapters use, with the exceptions that the text names."""

import math

from _f2_00 import PARTS, TITLES

from chb.figlib import FULL, figure

USES = {2: [1], 3: [1, 2], 5: [2, 4], 6: [2], 7: [4, 5], 8: [2, 5, 6, 7], 9: [2, 3], 10: [7], 11: [2, 3], 12: [1, 7], 13: [2, 3], 14: [1, 3]}
FULLDOT, RING = 2, 1
PATHS = [("home", {**{n: FULLDOT for n in (1, 2, 4, 5, 7, 12, 13, 14)}, 3: RING, 9: RING}),
         ("first course", {n: FULLDOT for n in (1, 2, 3, 4, 12, 14)}),
         ("supervisor", {n: FULLDOT for n in (1, 3, 6, 11, 13, 14)})]
LENT = {"first course": {7}, "supervisor": {2}}       # what the text tells the reader to look up on the way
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
COLS = [7.7, 9.9, 12.1]

ALT = ("A list of the fourteen chapters in four parts, with a dot for each one. Arcs on the left join a chapter to the later chapters that "
       "use it. Chapter 2 has the most arcs. Three columns on the right mark three reading ways: at home, before the first course, "
       "and for a person who supervises.")


@figure("f2-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map", alt=ALT)
def graph(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), title, pos="right", color="accent", gap=0)
    for (name, _), x in zip(PATHS, COLS, strict=True):
        c.text((x, HEAD[PARTS[0][0]] + 0.1), name, size="small")
    for n, before in USES.items():
        for u in before:
            if u == n - 1:
                c.segment((0.1, Y[u]), (0.1, Y[n]), color="muted", width=0.6)
                continue
            a, b = Y[u], Y[n]
            bow = 0.24 * (n - u)
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)],
                   color="muted", width=0.6)
    for n in range(1, 15):
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), f"{n}  {TITLES[n]}", pos="right", gap=0)
        for (_, path), x in zip(PATHS, COLS, strict=True):
            mark = path.get(n)
            if mark:
                c.point((x, Y[n]), color="accent", r=2.2, hollow=mark == RING)
            else:
                c.point((x, Y[n]), color="light", r=0.9)
    c.view(-3.2, 13.2, y + 0.2, 0.25)
