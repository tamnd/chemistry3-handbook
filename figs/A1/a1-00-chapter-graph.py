"""A1, How to use this book, fig:a1-chapter-graph. The fourteen chapters, what each one uses, and three ways through them."""

import math

from _a1_00 import ANALYTE, INDICATOR, PARTS, PATHS, PRODUCT, STRUT, TITLES, USES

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
COLS = ((7.75, ANALYTE, "the whole", "book"), (9.75, PRODUCT, "I have to", "judge results"), (12.0, INDICATOR, "before the course", "with the burette"))


@figure("a1-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A list of the fourteen chapters in four parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: 1 to 2 to 3; 4 to 5 to 7, and 4 to 6; 3 to 8, 9, 10, 11 and 12; 11 to 13 to 14. "
            "Three columns on the right mark three ways: the whole book; I have to judge results, with Chapters 1, 2, 3, 11, 13 and 14; before the course with the burette, with 3, 4, 5, 7, 8, 9 and 13.")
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
        for n in TITLES:
            if n in path:
                c.circle((x, Y[n]), 0.19, fill=ink, color="white", width=1.2)
                c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
    c.view(-1.5, 13.5, y + 0.2, 0.95)
