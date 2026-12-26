"""Q1, How to use this book, fig:q1-chapter-graph. The fourteen chapters, what each one uses, and four ways through them."""

import math

from _q1_00 import MINUS, PARTLY, PARTS, PATHS, PLUS, POTENTIAL, SQUARE, STRUT, TITLES, USES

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
COLS = ((6.9, PLUS, "the whole", "book"), (8.6, MINUS, "what is", "a bond?"), (10.3, SQUARE, "I use a", "program"), (12.0, POTENTIAL, "light and", "spectra"))


@figure("q1-00-chapter-graph", size=(FULL, 3.4), aspect="auto", kind="map",
        alt="A list of the fourteen chapters in three parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: 1 to 2 to 3 to 4 to 5 to 7; 5, 6 and 7 to 8; 3, 5 and 7 to 9; 5 and 7 to 10; 6 and 10 to 11; "
            "2 and 7 to 12; 6, 7, 8 and 11 to 13; 8, 11 and 13 to 14. Four columns on the right mark four ways: the whole book; what is a bond, with Chapters 1 to 7, 10, 11 and 12; I use a program, with all but 9 and 12; "
            "light and spectra, with 1 to 7 and 9. In the second and the third way the mark of Chapter 4 is pale, because two sections of it are enough.")
def graph(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", size="small", color="accent", gap=0)
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.13 * (n - u) if n - u > 1 else 0.0
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)], color="muted", width=0.8)
    for n, name in TITLES.items():
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), STRUT + f"{n}  {name}".replace("₂", r"\textsubscript{2}"), pos="right", size="small", gap=0)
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
    c.view(-1.5, 13.0, y + 0.2, 1.0)
