"""M2, How to use this book, fig:m2-chapter-graph. The fourteen chapters, what each one uses, and four ways through them."""

import math

from _m2_00 import FULL, ONE, PARTS, PATHS, RIGHT, STRUT, TITLES, TWO, USES, WRONG, figure

ROW, GAP = 0.43, 0.06
Y, HEAD, y = {}, {}, 0.0
for title, chapters in PARTS:
    y -= GAP
    HEAD[title] = y
    y -= ROW
    for n in chapters:
        Y[n] = y
        y -= ROW
COLS = ((7.9, ONE, "the whole", "book"), (9.5, RIGHT, "structures", ""), (11.1, TWO, "electrons", ""), (12.7, WRONG, "faults", "and ions"))


@figure("m2-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A list of the fourteen chapters in five parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: 3 to 4, 1 to 5, 4 to 6, 7 to 8, 9 to 10, 9 to 11, 11 to 12, 4 to 13, 4 to 14. "
            "Four columns on the right mark four ways: the whole book; structures, with Chapters 1, 2, 3, 4, 5, 13 and 14; electrons, with 1, 7, 8 and 13; faults and ions, with 1, 4, 9, 10, 11 and 12.")
def views(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", size="small", color="accent", gap=0)
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.1 * (n - u) + 0.05 if n - u > 1 else 0.0
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)], color="muted", width=0.9)
    for n, name in TITLES.items():
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), STRUT + f"{n}  {name}", pos="right", size="small", gap=0)
    for (x, ink, one, two), (_, path) in zip(COLS, PATHS, strict=True):
        if two:
            c.text((x, 0.62), STRUT + one, size="small", color=ink)
            c.text((x, 0.2), STRUT + two, size="small", color=ink)
        else:
            c.text((x, 0.2), STRUT + one, size="small", color=ink)
        last = sorted(path)
        c.segment((x, Y[last[0]]), (x, Y[last[-1]]), color=ink, width=0.8)
        for n in path:
            c.circle((x, Y[n]), 0.19, fill=ink, color="white", width=1.2)
            c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
    c.view(-1.15, 13.5, y + 0.2, 0.95)
