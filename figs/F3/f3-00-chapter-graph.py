"""F3, How to use this book, fig:f3-chapter-graph. The thirteen chapters, what each one uses, and three reading paths.

The uses and the paths are those of docs/plan/volumes/F3.md, Section 3 (_f3_00.py). The program tests that each path holds
what its chapters use, with the exceptions that the text names."""

import math

from _f3_00 import PARTS, PATHS, TITLES, USES

from chb.figlib import FULL, figure

ROW, GAP = 0.52, 0.16
Y, HEAD, y = {}, {}, 0.0
for title, chs in PARTS:
    y -= GAP
    HEAD[title] = y
    y -= ROW
    for n in chs:
        Y[n] = y
        y -= ROW
COLS = [7.6, 9.7, 11.9]


@figure("f3-00-chapter-graph", size=(FULL, 3.3), aspect="auto", kind="map",
        alt="A list of the thirteen chapters in four parts, with a dot for each one. Lines on the left join a chapter to the later chapters "
            "that use it. Most lines start at Chapter 3, Scatter: they go to 4, 5, 8, 9, 10 and 11. Chapters 5, 6 and 7 hang together, 8 uses 7, "
            "11 uses 8, 12 uses 6 and 13 uses 11. Three columns on the right mark three reading paths: the whole book, a report with Chapters 1, 3, "
            "5, 6, 7 and 9, and reading papers with Chapters 3 and 7 to 11.")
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
    c.view(-2.1, 13.2, y + 0.2, 0.25)
