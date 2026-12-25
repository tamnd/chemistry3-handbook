"""F7, How to use this book, fig:f7-chapter-graph. The fourteen chapters, what each one uses, and four ways through them."""

import math

from _f7_00 import HALF, IMPROPER, INVERSION, MIRROR, PARTS, PATHS, STRUT, TITLES, TURN, USES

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
COLS = ((7.0, TURN, "the whole", "book"), (8.95, MIRROR, "bands and", "spectra"), (10.75, INVERSION, "orbitals", ""), (12.4, IMPROPER, "crystals", ""))
assert len(COLS) == len(PATHS)


@figure("f7-00-chapter-graph", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="A list of the fourteen chapters in five parts, with a dot for each one. Lines on the left join a chapter to a later one that needs it: 1 to 2; 2 to 3, 4 and 13; 4 to 5 to 6 to 7; 7 to 8 and 10; 8 to 9; 10 to 11 to 12; 5 to 13; 4 and 9 to 14. "
            "Four columns on the right mark four ways: the whole book; bands and spectra, with Chapters 1 to 9; orbitals, with 1, 2, 4 to 7, a half dot at 9, and 10 to 12; crystals, with 1, 2, 3, 5 and 13.")
def graph(c):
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
    for (x, ink, one, two), (way, path) in zip(COLS, PATHS, strict=True):
        c.text((x, 0.66 if two else 0.43), STRUT + one, size="small", color=ink)
        if two:
            c.text((x, 0.2), STRUT + two, size="small", color=ink)
        last = sorted(path)
        c.segment((x, Y[last[0]]), (x, Y[last[-1]]), color=ink, width=0.8)
        for n in last:
            half = (way, n) in HALF
            c.circle((x, Y[n]), 0.2, fill="white" if half else ink, color=ink if half else "white", width=1.2)
            if half:
                c.polygon([(x + 0.2 * math.sin(math.pi * k / 20), Y[n] - 0.2 * math.cos(math.pi * k / 20)) for k in range(21)], fill=ink, color=None)
                c.text((x - 0.28, Y[n]), f"{n}", size="tiny", color=ink, pos="left", gap=0)
            else:
                c.text((x, Y[n]), rf"\textbf{{{n}}}", size="tiny", color="white", gap=0)
    c.view(-1.5, 13.3, y + 0.2, 1.0)
