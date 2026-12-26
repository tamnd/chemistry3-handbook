"""M1, How to use this book, fig:m1-chapter-graph. The fourteen chapters, what each one uses, and three ways through them."""

import math

from _m1_00 import GREY, ONE, PARTS, PATHS, STRUT, THREE, TITLES, TWO, USES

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
COLS = ((8.0, GREY, "the whole", "book"), (10.1, TWO, "work with", "plastics"), (12.2, THREE, "soft matter,", "biology"))
assert len(COLS) == len(PATHS) and ONE


@figure("m1-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A list of the fourteen chapters in four parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: 1 to 2 and 13; 2 to 3; 3 to 4, 7, 11 and 13; 4 to 5 and 12; 5 to 6; 7 to 8, 9 and 10; "
            "8 to 12 and 14; 11 to 13; 12 to 14; 13 to 14. Three columns on the right mark three ways: the whole book; for work with plastics, Chapters 1, 3, 4, 7, 13 and 14; towards soft matter and biology, Chapters 1 to 6, 10 and 13.")
def chapters_(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", size="small", color="accent", gap=0)
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.115 * (n - u) if n - u > 1 else 0.0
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
    c.view(-1.5, 13.3, y + 0.2, 1.0)
