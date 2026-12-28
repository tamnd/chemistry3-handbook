"""T2, How to use this book, fig:t2-chapter-graph. The twelve chapters, what each one uses, and three ways through them."""

import math

from _t2 import MOLECULES, MOMENTUM, STILL, STRUT
from _t2_00 import PARTLY, PARTS, PATHS, TITLES, USES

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
COLS = ((8.6, MOMENTUM, "the whole", "book"), (10.4, STILL, "for the", "columns"), (12.2, MOLECULES, "I look at", "nature"))


@figure("t2-00-chapter-graph", size=(FULL, 3.2), aspect="auto", kind="map",
        alt="A list of the twelve chapters in three parts, with a dot for each one. Lines on the left join a chapter to a later one "
            "that uses it: 1 to 2 to 3 to 4 to 5; 2 and 5 to 6; 3 and 5 to 7; 8 to 9; 4, 5 and 8 to 10; 2, 3 and 4 to 11; 4 to 12. "
            "Nothing goes to 8. Three columns on the right mark three ways: the whole book; for the columns, with Chapters 1, 4, 8, 9, "
            "10 and a pale 12; I look at nature, with 1 to 5 and a pale 11 and 12. A pale mark means that a part is enough.")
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
    c.view(-1.3, 13.2, y + 0.2, 1.0)
