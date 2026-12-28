"""T3, How to use this book, fig:t3-chapter-graph. The twelve chapters, what each one uses, and three ways through them."""

import math

from _t3 import GONE, GREY, MASS, STRUT
from _t3_00 import PARTLY, PARTS, PATHS, TITLES, USES

from chb.figlib import FULL, figure

ROW, GAP = 0.5, 0.12
Y, HEAD, y = {}, {}, 0.0
for title, chapters in PARTS:
    y -= GAP
    HEAD[title] = y
    y -= ROW
    for n in chapters:
        Y[n] = y
        y -= ROW
COLS = ((8.6, GREY, "the whole", "book"), (10.4, MASS, "in a", "laboratory"), (12.2, GONE, "in a", "shop"))


@figure("t3-00-chapter-graph", size=(FULL, 3.2), aspect="auto", kind="map",
        alt="A list of the twelve chapters in three parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: "
            "1 to 2 to 3 to 4 to 5 to 6; 1, 2 and 3 to 7, 8 and 9; 3, 4 and 6 to 10; 10 to 11; 2, 8, 9 and 11 to 12. "
            "Three columns on the right mark three ways: the whole book; in a laboratory, with Chapters 2 to 6 and a pale 9 and 10; "
            "in a shop, with 1, 2, 10, 11, 12 and a pale 7 and 8. A pale mark means that a part is enough.")
def views(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", size="small", color="accent", gap=0)
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.13 * (n - u) if n - u > 1 else 0.0
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)], color="muted", width=0.8)
    for n, name in TITLES.items():
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), STRUT + f"{n}  {name}", pos="right", size="small", gap=0)
    for (x, ink, one, two), (key, path) in zip(COLS, PATHS, strict=True):
        c.text((x, 0.66), STRUT + one, size="small", color=ink)
        c.text((x, 0.2), STRUT + two, size="small", color=ink)
        last = sorted(path)
        c.segment((x, Y[last[0]]), (x, Y[last[-1]]), color=ink, width=0.8)
        for n in TITLES:
            if n in path:
                part = (key, n) in PARTLY
                c.circle((x, Y[n]), 0.2, fill="white" if part else ink, color=ink if part else "white", width=1.2)
                c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color=ink if part else "white", gap=0)
    c.view(-1.5, 13.2, y + 0.2, 1.0)
