"""F1, How to use this book, fig:f1-volume-map. The thirteen chapters, what each needs, three ways through, and the later volumes.

The needs, the ways and the uses are those of docs/plan/volumes/F1.md, sections 3, 4 and 5. The program tests that each way
holds what its chapters need, with the exceptions that the text names."""

import math

from _f1_00 import NEEDS, PARTS, TITLES

from chb.figlib import FULL, figure

WAYS = [("all", set(range(1, 14))), ("P2", {1, 2, 4, 12}), ("spectrum", {2, 8, 9, 10})]
LENT = {"spectrum": {3, 7}}                       # what the text tells the reader to look up on the way
for name, way in WAYS:
    for ch in way:
        assert set(NEEDS.get(ch, [])) - way <= LENT.get(name, set()), (name, ch)

USED = [("P2", {2, 3, 4, 12}), ("P3", {4, 5, 6}), ("P4", {3, 7, 9, 13}), ("P5", {9, 10, 11}), ("Q1", {8, 9, 10, 12}),
        ("F3", {6, 11}), ("F5", {2, 13}), ("T1", {3, 6, 9, 11, 12, 13})]

ROW, GAP = 0.52, 0.18
Y, HEAD, y = {}, {}, 0.0
for title, chs in PARTS:
    y -= GAP
    HEAD[title] = y
    y -= ROW
    for n in chs:
        Y[n] = y
        y -= ROW
WAY_X = [7.05, 7.9, 9.15]
USED_X = [10.65 + 0.78 * k for k in range(len(USED))]

ALT = ("A list of the thirteen chapters in four parts. Arcs on the left join a chapter to a later one that needs it: 3 to 9, 4 to "
       "5, 6, 7 and 13, 5 to 7, 7 to 9 and 13, and 8 to 9. Three columns mark three ways through the book. Eight more columns, one for "
       "each of eight later volumes, mark the chapters that the volume uses. Chapter 1 has a mark in every column of a volume.")


@figure("f1-00-volume-map", size=(FULL, 3.6), aspect="auto", kind="map", alt=ALT)
def graph(c):
    top = HEAD[PARTS[0][0]]
    c.text(((WAY_X[0] + WAY_X[-1]) / 2, top + 0.68), "ways through", size="small", color="muted")
    c.text(((USED_X[0] + USED_X[-1]) / 2, top + 0.68), "used by these volumes", size="small", color="muted")
    c.segment((WAY_X[0] - 0.3, top + 0.36), (WAY_X[-1] + 0.6, top + 0.36), color="muted", width=0.4)
    c.segment((USED_X[0] - 0.3, top + 0.36), (USED_X[-1] + 0.3, top + 0.36), color="muted", width=0.4)
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), title, pos="right", color="accent", gap=0)
    for (name, _), x in zip(WAYS, WAY_X, strict=True):
        c.text((x, top + 0.02), name, size="small")
    for (name, _), x in zip(USED, USED_X, strict=True):
        c.text((x, top + 0.02), name, size="small")
    for n, before in NEEDS.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.0 if n - u == 1 else 0.22 * (n - u)
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30))
                    for k in range(31)], color="muted", width=0.6)
    for n in range(1, 14):
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), f"{n}  {TITLES[n]}", pos="right", gap=0)
        for (_, way), x in zip(WAYS, WAY_X, strict=True):
            c.point((x, Y[n]), color="accent" if n in way else "light", r=2.2 if n in way else 0.9)
        for (_, chs), x in zip(USED, USED_X, strict=True):
            on = n in chs or n == 1
            c.point((x, Y[n]), color="#8A5A12" if on else "light", r=2.2 if on else 0.9)
    c.view(-2.2, USED_X[-1] + 0.4, y + 0.2, top + 0.95)
