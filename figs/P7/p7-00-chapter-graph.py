"""P7, How to use this book, fig:p7-chapter-graph. The fourteen chapters, what each one uses, and four ways through them."""

import math

from _p7_00 import GREY, OXIDIZED, PARTS, PATHS, REDUCED, STRUT, TITLES, USES, WATER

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
COLS = ((7.1, GREY, "the whole", "book"), (8.9, OXIDIZED, "batteries,", "hydrogen"), (10.7, WATER, "metals", "and water"), (12.4, REDUCED, "from", "biology"))


@figure("p7-00-chapter-graph", size=(FULL, 3.45), aspect="auto", kind="map",
        alt="A list of the fourteen chapters in three parts, with a dot for each one. Lines on the left join a chapter to a later one that uses it: 1 to 2; 2 to 3, 5 and 14; 3 to 4 and 5; 4 to 11; 5 to 6, 7, 8 and 12; 7 to 9, 12 and 13; "
            "9 to 10, 11 and 13; 11 to 13. Four columns on the right mark four ways: the whole book; batteries and hydrogen, with Chapters 1, 2, 5, 6, 7, 9, 11 and 13; metals and water, with 2, 5, 7, 9 and 12; from biology, with 1, 2, 3, 5 and 8.")
def chapters_(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", size="small", color="accent", gap=0)
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.1 * (n - u) if n - u > 1 else 0.0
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
    c.view(-1.3, 13.2, y + 0.2, 1.0)
