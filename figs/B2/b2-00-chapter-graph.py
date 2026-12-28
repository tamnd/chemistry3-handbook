"""B2, How to use this book, fig:b2-chapter-graph. The fourteen chapters, what each one uses, and three ways through them."""

import math

from _b2 import STRUT
from _b2_00 import BLUE, OCHRE, PARTS, PATHS, TEAL, TITLES, USES
from chb.figlib import FULL, figure

ROW, GAP = 0.47, 0.13
Y, HEAD, y = {}, {}, 0.0
for title, chapters in PARTS:
    y -= GAP
    HEAD[title] = y
    y -= ROW
    for n in chapters:
        Y[n] = y
        y -= ROW
COLS = ((7.4, BLUE, "the whole", "book"), (9.6, OCHRE, "how the ATP", "is counted"), (12.0, TEAL, "the", "plant"))


@figure("b2-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A list of the fourteen chapters in four parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: 1 to 2 to 3 to 4 to 5; 4 to 10 and 12; 5 to 6, 7 and 13; 7 to 8, 9 and 10; 10 to 11 to 12; 8, 9 and 13 to 14. "
            "Three columns on the right mark three ways: the whole book; how the ATP is counted, with Chapters 2, 3, 4, 5, 7, 10 and 11; the plant, with 2, 3, 4, 5, 10, 11, 12 and 13.")
def graph(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", color="accent", gap=0)
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.13 * (n - u) if n - u > 1 else 0.0
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)], color="muted", width=0.8)
    for n, name in TITLES.items():
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), STRUT + f"{n}  {name}", pos="right", gap=0)
    for (x, ink, one, two), (_, path) in zip(COLS, PATHS, strict=True):
        c.text((x, 0.62), STRUT + one, size="small", color=ink)
        c.text((x, 0.24), STRUT + two, size="small", color=ink)
        last = sorted(path)
        c.segment((x, Y[last[0]]), (x, Y[last[-1]]), color=ink, width=0.8)
        for n in last:
            c.circle((x, Y[n]), 0.19, fill=ink, color="white", width=1.2)
            c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
    c.view(-1.5, 13.5, y + 0.2, 0.95)
