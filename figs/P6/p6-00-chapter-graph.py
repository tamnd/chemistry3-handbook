"""P6, How to use this book, fig:p6-chapter-graph. The fourteen chapters, what each one uses, and four ways through them."""

import math

from _p6 import ENERGY, FACTOR, MANY, STRUT, WAY
from _p6_00 import PARTS, PATHS, TITLES, USES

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
COLS = ((7.1, WAY, "the whole", "book"), (9.0, ENERGY, "what the", "program prints"), (11.05, FACTOR, "crystals", "and cold"), (12.75, MANY, "liquids", "and chains"))


@figure("p6-00-chapter-graph", size=(FULL, 3.5), aspect="auto", kind="map",
        alt="A list of the fourteen chapters in five parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: 1 to 2 to 3 to 4 to 5; 5 to 6, 7 and 8; 6 to 7 to 14; 8 to 9; 4 to 10 to 11; 3 to 12 and 13. "
            "Four columns on the right mark four ways: the whole book; what the program prints, with Chapters 1 to 5, 7 and 14; crystals and cold, with 1 to 5, 8, 9 and 13; liquids and chains, with 1 to 4 and 10 to 13.")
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
        for n in last:
            c.circle((x, Y[n]), 0.2, fill=ink, color="white", width=1.2)
            c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
    c.view(-1.6, 13.7, y + 0.2, 1.0)
