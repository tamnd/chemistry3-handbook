"""P2, How to use this book, fig:p2-chapter-graph. The thirteen chapters, what each one uses, and five reading paths.

The uses are those of docs/plan/volumes/P2.md, section 3. Each chapter uses the one before it, apart from 6 (only two words of
Chapter 5), 8 and 11. An arc joins a chapter to a later one that also uses it. The program tests that each path holds what its
chapters use, with the exceptions that the text names."""

import math

from _p2_00 import PARTS, TITLES

from chb.figlib import FULL, figure

USES = {2: [1], 3: [2], 4: [3], 5: [2, 4], 6: [1, 2, 3], 7: [5, 6], 8: [2, 5], 9: [8], 10: [8], 11: [4, 5], 12: [6, 11],
        13: [2, 5, 6, 8, 9, 10]}
FULLDOT, RING = 2, 1
PATHS = [("core", {n: FULLDOT for n in (1, 2, 3, 4, 5, 6, 8, 11)}),
         ("clock", {n: FULLDOT for n in (1, 2, 6)}),
         ("sea", {n: FULLDOT for n in (1, 2, 5, 8, 9, 10, 13)}),
         ("battery", {n: FULLDOT for n in (1, 2, 3, 4, 5, 11, 12)}),
         ("term", {**{n: FULLDOT for n in (*range(1, 10), 11)}, 10: RING, 12: RING, 13: RING})]
LENT = {"clock": {3}, "sea": {4, 6}, "battery": {6}}       # what the text tells the reader to look up on the way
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
COLS = [7.5, 8.75, 10.0, 11.25, 12.5]

ALT = ("A list of the thirteen chapters in five parts, with a dot for each one. Arcs on the left join a chapter to the later "
       "chapters that use it. Chapters 2 and 5 have the most arcs. Five columns on the right mark five reading paths: the core, "
       "the clock, the sea, the battery and a course of one term.")


@figure("p2-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map", alt=ALT)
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
    for n in range(1, 14):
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
