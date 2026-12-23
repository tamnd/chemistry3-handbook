"""P3, How to use this book, fig:p3-chapter-graph. The fourteen chapters, what each one uses, and three ways through them."""

import math

from _p3 import ENTROPY, GIBBS, STRUT, WORK
from _p3_00 import PARTS, PATHS, TITLES, USES

from chb.figlib import FULL, figure

ROW, GAP = 0.5, 0.14
Y, HEAD, y = {}, {}, 0.0
for title, chapters in PARTS:
    y -= GAP
    HEAD[title] = y
    y -= ROW
    for n in chapters:
        Y[n] = y
        y -= ROW
COLS = ((7.9, GIBBS, "the whole", "book"), (10.0, WORK, "how far", "does it go?"), (12.1, ENTROPY, "water", "and life"))


@figure("p3-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A list of the fourteen chapters in four parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: from 1 in a row to 7; 7 to 8, 9 and 12; 9 to 10 to 11; 12 to 13 to 14, and 8 to 13. "
            "Three columns on the right mark three ways: the whole book; how far does it go, with Chapters 1, 2, 3, 4, 6, 7, 12 and 13; water and life, with 1, 2, 4, 6, 7, 9, 10, 11, 12 and 14.")
def graph(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title.replace("  ", r"\quad "), pos="right", color="accent", gap=0)
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.13 * (n - u) if n - u > 1 else 0.0
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)],
                   color="muted", width=0.8)
    for n, name in TITLES.items():
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), STRUT + f"{n}  {name}", pos="right", gap=0)
    for (x, ink, one, two), (_, path) in zip(COLS, PATHS, strict=True):
        c.text((x, 0.62), STRUT + one, size="small", color=ink)
        c.text((x, 0.24), STRUT + two, size="small", color=ink)
        last = sorted(path)
        c.segment((x, Y[last[0]]), (x, Y[last[-1]]), color=ink, width=0.8)
        for n in TITLES:
            if n in path:
                c.circle((x, Y[n]), 0.19, fill=ink, color="white", width=1.2)
                c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
    c.view(-1.5, 13.5, y + 0.2, 0.95)
