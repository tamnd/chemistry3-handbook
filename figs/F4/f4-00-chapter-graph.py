"""F4, How to use this book, fig:f4-chapter-graph. The thirteen chapters, what each one uses, and three reading paths.

The uses are the five lines of order of docs/plan/volumes/F4.md, section 3.1. The program tests that each path holds what its
chapters use, with the exceptions that the text names."""

import math

from _f4_00 import PARTS, TITLES

from chb.figlib import FULL, figure

USES = {2: [1], 3: [2], 4: [3], 6: [5], 7: [6], 8: [5], 9: [8], 10: [9], 11: [6], 12: [5, 11], 13: [12]}
PATHS = [("whole book", set(range(1, 14))), ("organic", set(range(5, 13))), ("labels", {1, 2, 3, 4, 13})]
LENT = {"labels": {12}}                  # Chapter 13 says itself what it borrows from Chapter 12
for name, path in PATHS:
    for ch in path:
        assert set(USES.get(ch, [])) - path <= LENT.get(name, set()), (name, ch)

ROW, GAP = 0.52, 0.16
Y, HEAD, y = {}, {}, 0.0
for title, chs in PARTS:
    y -= GAP
    HEAD[title] = y
    y -= ROW
    for n in chs:
        Y[n] = y
        y -= ROW
COLS = [8.4, 10.3, 12.2]

ALT = ("A list of the thirteen chapters in four parts, with a dot for each one. Lines on the left join a chapter to the later chapters "
       "that use it. Chapters 1 to 4 hang together, and no line goes from them to Chapter 5. From Chapter 5 lines go to 6, 8 and 12, "
       "from 6 to 11, and from 11 to 12. Three columns on the right mark three reading paths: the whole book, the organic half with "
       "Chapters 5 to 12, and labels and salts with Chapters 1 to 4 and 13.")


@figure("f4-00-chapter-graph", size=(FULL, 3.3), aspect="auto", kind="map", alt=ALT)
def graph(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), title, pos="right", color="accent", gap=0)
    for (name, _), x in zip(PATHS, COLS, strict=True):
        c.text((x, HEAD[PARTS[0][0]] + 0.1), r"\strut " + name, size="small")
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            if u == n - 1:
                c.segment((0.1, a), (0.1, b), color="muted", width=0.6)
                continue
            bow = 0.24 * (n - u)
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30))
                    for k in range(31)], color="muted", width=0.6)
    for n in range(1, 14):
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), f"{n}  {TITLES[n]}", pos="right", gap=0)
        for (_, path), x in zip(PATHS, COLS, strict=True):
            c.point((x, Y[n]), color="accent" if n in path else "light", r=2.2 if n in path else 0.9)
    c.view(-1.9, 13.4, y + 0.2, 0.25)
