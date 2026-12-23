"""I1, How to use this book, fig:i1-chapter-graph. The fourteen chapters, what each one leans on, and three ways through them."""

import math

from _i1_00 import BLUE, MARK, PARTS, PATHS, STRUT, TITLES, USES, VIOLET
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
COLS = ((7.4, BLUE, "the whole", "book"), (9.5, MARK, "I have an", "examination"), (12.1, VIOLET, "I want to know", "about the world"))


@figure("i1-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A list of the fourteen chapters in four parts, with a dot for each one. Lines on the left join a chapter to a later one that leans on it: 2 to 4, 5, 6, 11 and 12; 3 to 9, 10 and 11; 1 and 8 to 13. "
            "Three columns on the right mark three ways: the whole book; I have an examination, with Chapters 1, 2, 3, 6, 7, 8, 9 and 11; I want to know about the world, with 2, 6, 8, 9 and 14.")
def graph(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", color="accent", gap=0)
    ink = {1: "muted", 2: BLUE, 3: "#B45309", 8: "muted"}
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.13 * (n - u)
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)], color=ink[u], width=0.8)
    for n, name in TITLES.items():
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), STRUT + f"{n}  {name}", pos="right", gap=0)
    for (x, colour, one, two), (_, path) in zip(COLS, PATHS, strict=True):
        c.text((x, 0.62), STRUT + one, size="small", color=colour)
        c.text((x, 0.24), STRUT + two, size="small", color=colour)
        last = sorted(path)
        c.segment((x, Y[last[0]]), (x, Y[last[-1]]), color=colour, width=0.8)
        for n in sorted(path):
            c.circle((x, Y[n]), 0.19, fill=colour, color="white", width=1.2)
            c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
    c.view(-1.6, 13.5, y + 0.2, 0.95)
