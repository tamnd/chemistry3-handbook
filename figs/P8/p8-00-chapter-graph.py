"""P8, Introduction, fig:p8-chapter-graph. The thirteen chapters, what each one uses, and three ways through them."""

import math

from _p8_00 import PARTLY, PARTS, PATHS, TITLES, USES

from chb.figlib import FULL, figure

STRUT = r"\strut "
ROW, GAP = 0.47, 0.1
Y, HEAD, y = {}, {}, 0.0
for title, chapters in PARTS:
    y -= GAP
    HEAD[title] = y
    y -= ROW
    for n in chapters:
        Y[n] = y
        y -= ROW
COLS = ((8.4, "#174F86", "the whole", "book"), (10.3, "#15803D", "for the", "powders"), (12.2, "#BE123C", "for the", "creams"))


@figure("p8-00-chapter-graph", size=(FULL, 3.5), aspect="auto", kind="map",
        alt="A list of the thirteen chapters in four parts, with a dot for each one. Lines on the left join a chapter to a later one that "
            "uses it: 1 to 2 to 3 to 4; 5 to 6; 2, 3 and 6 to 7; 4 to 8 to 9; 1 to 10 to 11; 2, 4, 8 and 11 to 12; 3, 10 and 12 to 13. "
            "Nothing goes to 5. Three columns on the right mark three ways: the whole book; for the powders, with 5, 6 and 7 and a pale "
            "1, 2, 3 and 13; for the creams, with 1, 2 and 8 to 12 and a pale 3, 4 and 13. A pale mark means that a part is enough.")
def views(c):
    for title, _ in PARTS:
        c.text((0.4, HEAD[title]), STRUT + title, pos="right", size="small", color="accent", gap=0)
    for n, before in USES.items():
        for u in before:
            a, b = Y[u], Y[n]
            bow = 0.13 * (n - u) if n - u > 1 else 0.0
            c.path([(0.1 - bow * math.sin(math.pi * k / 30), (a + b) / 2 + (a - b) / 2 * math.cos(math.pi * k / 30)) for k in range(31)], color="muted", width=0.8)
    for n, name in TITLES.items():
        c.point((0.1, Y[n]), color="accent", r=2.0)
        c.text((0.4, Y[n]), STRUT + f"{n}  {name}", pos="right", size="small", gap=0)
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
    c.view(-1.5, 13.2, y + 0.2, 1.0)
