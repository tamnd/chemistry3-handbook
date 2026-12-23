"""S14, How to use this book, fig:s14-chapter-graph. The twelve chapters, what each one uses, and three ways through them."""

import math

from _s14_00 import PARTS, PATHS, TITLES, USES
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
COLS = [7.9, 9.8, 12.0]


@figure("s14-00-chapter-graph", size=(FULL, 3.2), aspect="auto", kind="map",
        alt="A list of the twelve chapters in three parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: 2 to 3 and 8, "
            "3 to 11, 4 to 5, 6 and 11, 5 and 6 to 9, 6 to 7, 9 to 10, and 8, 9, 10 and 11 to 12. Three columns on the right mark three ways: the whole book, "
            "grade 7 with Chapters 2, 3 and 4, and why things melt with Chapters 1, 2, 4 and 9 to 12.")
def graph(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), r"\strut " + title, pos="right", color="accent", gap=0)
    for (name, _), x in zip(PATHS, COLS, strict=True):
        c.text((x, HEAD[PARTS[0][0]] + 0.1), r"\strut " + name, size="small")
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            if u == n - 1:
                c.segment((0.1, a), (0.1, b), color="muted", width=0.6)
                continue
            bow = 0.17 * (n - u)
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)], color="muted", width=0.6)
    for n in TITLES:
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), r"\strut " + f"{n}  {TITLES[n]}", pos="right", gap=0)
        for (name, path), x in zip(PATHS, COLS, strict=True):
            c.point((x, Y[n]), color="accent" if n in path else "light", r=2.2 if n in path else 0.9)
    c.view(-1.9, 13.4, y + 0.2, 0.25)
