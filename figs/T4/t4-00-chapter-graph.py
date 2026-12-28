"""T4, How to use this book, fig:t4-chapter-graph. The fourteen chapters, what each one uses, and four ways through them."""

import math

from _t4_00 import FULL, GONE, MASS, PARTLY, PARTS, PATHS, RIGHT, ROUND, STRUT, TITLES, USES, figure

ROW, GAP = 0.44, 0.08
Y, HEAD, y = {}, {}, 0.0
for title, chapters in PARTS:
    y -= GAP
    HEAD[title] = y
    y -= ROW
    for n in chapters:
        Y[n] = y
        y -= ROW
COLS = ((8.1, MASS, "the whole", "book"), (9.6, RIGHT, "bread", ""), (11.1, ROUND, "bottle", "and dye"), (12.6, GONE, "the", "neighbour"))


@figure("t4-00-chapter-graph", size=(FULL, 3.55), aspect="auto", kind="map",
        alt="A list of the fourteen chapters in four parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: 3 to 4, 4 to 5, 4 to 6, 3 to 12, 9 to 10. "
            "Four columns on the right mark four ways: the whole book; bread, with Chapters 2, 3, 4, 5, 8 and 13; bottle and dye, with 1, 2, 9, 10, 11 and 12; the neighbour, with 1, a pale 4, 7, 13 and 14. A pale mark means that one section is enough.")
def views(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", size="small", color="accent", gap=0)
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.12 * (n - u) if n - u > 1 else 0.0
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
