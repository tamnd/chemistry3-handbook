"""P4, How to use this book, fig:p4-chapter-graph. The fifteen chapters, what each one uses, and three ways through them."""

import math

from _p4_00 import FORMED, HIDDEN, PARTS, PATHS, STRUT, TITLES, USED, USES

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
COLS = ((7.6, USED, "the whole", "book"), (9.7, FORMED, "numbers", "on my desk"), (11.8, HIDDEN, "gas", "and air"))


@figure("p4-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A list of the fifteen chapters in five parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: 1 to 2; 2 to 3, 4 and 5; 4 to 6; 5 to 7 to 8 to 9; 6 to 9, 10, 11 and 15; "
            "8 to 12 to 13; 10 to 14; 3 to 15. Three columns on the right mark three ways: the whole book; numbers on my desk, with Chapters 1, 2, 3, 5, 6, 11 and 15; gas and air, with 1, 2, 4, 5, 6, 7, 9, 10 and 14.")
def graph(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", size="small", color="accent", gap=0)
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.12 * (n - u) if n - u > 1 else 0.0
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)], color="muted", width=0.8)
    for n, name in TITLES.items():
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), STRUT + f"{n}  {name}", pos="right", size="small", gap=0)
    for (x, ink, one, two), (_, path) in zip(COLS, PATHS, strict=True):
        c.text((x, 0.66), STRUT + one, size="small", color=ink)
        c.text((x, 0.2), STRUT + two, size="small", color=ink)
        last = sorted(path)
        c.segment((x, Y[last[0]]), (x, Y[last[-1]]), color=ink, width=0.8)
        for n in TITLES:
            if n in path:
                c.circle((x, Y[n]), 0.2, fill=ink, color="white", width=1.2)
                c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
    c.view(-1.5, 13.0, y + 0.2, 1.0)
