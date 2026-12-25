"""S15, How to use this book, fig:s15-chapter-graph. The twelve chapters, what each one uses, and three ways through them."""

import math

from _s15 import MARK, STRUT
from _s15_00 import PARTS, PATHS, TITLES, USES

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
COLS = [7.9, 9.9, 12.0]


@figure("s15-00-chapter-graph", size=(FULL, 3.2), aspect="auto", kind="map",
        alt="A list of the twelve chapters in three parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: 1 to 2 and 12, 2 to 3, "
            "3 to 4, 5, 6 and 9, 4 to 10, 6 to 7, 8, 10 and 12, 7 to 8 and 11, 9 to 11. Three columns on the right mark three ways: the whole book, "
            "the short way without Chapter 11, and one evening with Chapters 1, 2, 3 and 6.")
def graph(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", color=MARK, gap=0)
    for (name, _), x in zip(PATHS, COLS, strict=True):
        c.text((x, HEAD[PARTS[0][0]] + 0.1), STRUT + name, size="small")
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            if u == n - 1:
                c.segment((0.1, a), (0.1, b), color="muted", width=0.6)
                continue
            bow = 0.17 * (n - u)
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)], color="muted", width=0.6)
    for n in TITLES:
        c.point((0.1, Y[n]), color=MARK, r=2.0)
        c.text((0.4, Y[n]), STRUT + f"{n}  {TITLES[n]}", pos="right", gap=0)
        for (_, path), x in zip(PATHS, COLS, strict=True):
            c.point((x, Y[n]), color=MARK if n in path else "light", r=2.2 if n in path else 0.9)
    c.view(-2.0, 13.4, y + 0.2, 0.25)
