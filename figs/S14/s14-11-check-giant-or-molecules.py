"""S14, Chapter 11, fig:gia-check-giant. Flat cuts through four solids: pairs, a net with four lines, rings of eight, a net of two kinds."""

import math

from _s14_11 import LINE, MOLECULAR, STRUT, frame, page, quartz, squares, step

from chb.figlib import FULL, elements, figure

COLOURS = "real"
W = 2.95


def eight(c, p, turn, q=0.42, r=0.13):
    pts = [step(p, turn + 45 * k, q * (1.12 if k % 2 else 0.9)) for k in range(8)]
    c.path(pts, closed=True, color=LINE, width=1.6)
    for a in pts:
        elements.atom(c, a, "S", r=r, show="none")


@figure("s14-11-check-giant-or-molecules", size=(FULL, 1.45), kind="structure",
        alt="Four square cuts. A: separate pairs of balls, each with one line. B: dark balls in a net with four lines each, and the lines go on to the frame. "
            "C: separate rings of eight yellow balls. D: a net of rings of two kinds of balls, and the lines go on to the frame.")
def check_giant(c):
    page(c, FULL, 1.45)
    y = 0.65
    for k, name in enumerate("ABCD"):
        x = 0.05 + k * (W + 0.5)
        if name == "A":
            for i in range(3):
                for j in range(3):
                    p, turn = (x + 0.52 + 0.95 * i, y + 0.52 + 0.95 * j), 30 if (i + j) % 2 else 120
                    a, b = step(p, turn, 0.2), step(p, turn + 180, 0.2)
                    c.segment(a, b, color=LINE, width=2.0)
                    for q in (a, b):
                        c.circle(q, 0.15, n=36, fill=MOLECULAR, color="white", width=0.5)
        elif name == "B":
            squares(c, (x, y, W, W), n=4, r=0.15)
        elif name == "C":
            for px, py, turn in ((0.75, 0.75, 0), (2.2, 0.75, 20), (0.75, 2.2, 25), (2.2, 2.2, 5)):
                eight(c, (x + px, y + py), turn)
        else:
            quartz(c, (x, y, W, W), b=0.92, at=(0.27, -0.42), r=(0.17, 0.13))
        frame(c, x, y, W, W)
        c.text((x + W / 2, 0.28), STRUT + rf"\textbf{{{name}}}")
    assert math.isclose(4 * W + 1.5, 13.3)
