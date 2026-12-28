"""T6, How to use this book, fig:t6-chapter-graph. The thirteen chapters, what each one uses, and four ways through them."""

import math

from _t6 import B, MADE, REAL, STRUT, TANK
from _t6_00 import PARTLY, PARTS, PATHS, TITLES, USES

from chb.figlib import FULL, figure

ROW, GAP = 0.44, 0.08
Y, HEAD, y = {}, {}, 0.0
for title, chapters in PARTS:
    y -= GAP
    HEAD[title] = y
    y -= ROW
    for n in chapters:
        Y[n] = y
        y -= ROW
COLS = ((8.1, REAL, "the whole", "book"), (9.6, TANK, "the", "tracer"), (11.1, "#8A5A00", "the", "grain"), (12.6, MADE, "heat", ""))


@figure("t6-00-chapter-graph", size=(FULL, 3.4), aspect="auto", kind="map",
        alt="A list of the thirteen chapters in four parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: 1 to 2, 2 to 3, 1 to 4, 4 to 5, 5 to 6, 1 to 7, 7 to 8, 2 to 9, 9 to 10, 10 to 11, 10 to 12, 9 to 13. "
            "Four columns on the right mark four ways: the whole book; the tracer, with Chapters 1, 7 and 8; the grain, with 1, 2, 9, 10, 11 and 13; heat, with 1, 4, 5, 6 and a pale 11. The pale mark means that one section is enough.")
def views(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", size="small", color="accent", gap=0)
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.13 * (n - u) if n - u > 1 else 0.0
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)], color="muted", width=0.9)
    for n, name in TITLES.items():
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), STRUT + f"{n}  {name}", pos="right", size="small", gap=0)
    for (x, ink, one, two), (key, path) in zip(COLS, PATHS, strict=True):
        if two:
            c.text((x, 0.62), STRUT + one, size="small", color=ink)
            c.text((x, 0.2), STRUT + two, size="small", color=ink)
        else:
            c.text((x, 0.2), STRUT + one, size="small", color=ink)
        last = sorted(path)
        c.segment((x, Y[last[0]]), (x, Y[last[-1]]), color=ink, width=0.8)
        for n in TITLES:
            if n in path:
                part = (key, n) in PARTLY
                c.circle((x, Y[n]), 0.19, fill="white" if part else ink, color=ink if part else "white", width=1.2)
                c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color=ink if part else "white", gap=0)
    c.view(-1.15, 13.4, y + 0.2, 0.95)
