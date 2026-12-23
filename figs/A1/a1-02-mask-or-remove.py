"""A1, Chapter 2, fig:sep-mask-or-remove. A neighbour is hidden in the same glass, or it goes out as a solid; what each way costs."""

from _a1_02 import ANALYTE, MATRIX, STRUT, TITRANT, WATER, cross_small, cup, go, lines, page

from chb.figlib import FULL, figure

H = 2.45
F_INK = "#0F6868"


def square(c, x, y, a=0.13):
    c.polygon([(x - a, y - a), (x + a, y - a), (x + a, y + a), (x - a, y + a)], fill=MATRIX, color=None)


SPOTS = ((-0.55, 0.45), (0.05, 0.3), (0.62, 0.55), (-0.25, 0.95), (0.0, 1.36))
GREY_SPOTS = ((-0.52, 1.33), (0.12, 0.7), (0.55, 1.3))


@figure("a1-02-mask-or-remove", size=(FULL, H), aspect="auto", kind="drawing",
        alt="In the middle a cup with five blue dots and three grey squares. To the left the mask: the same five dots and three squares, each square with a hood. To the right the separation: a cup "
            "with four blue dots, and a second one with the three squares and one lost blue dot. Below: what each way needs and costs.")
def ways(c):
    page(c, FULL, H)
    for x in (2.1, 6.73, 10.1, 12.35):
        w = 2.1 if x < 12 else 1.7
        cup(c, x, 2.65, w=w, h=2.1, level=0.82, colour=WATER)
    for x in (2.1, 6.73):
        for u, v in SPOTS:
            c.circle((x + u, 2.65 + v), 0.12, n=22, fill=ANALYTE, color=None)
        for u, v in GREY_SPOTS:
            square(c, x + u, 2.65 + v)
            if x < 3:
                c.arc((x + u, 2.65 + v - 0.02), 0.25, -20, 200, color=F_INK, width=3.0)
    for u, v in SPOTS[:4]:
        c.circle((10.1 + u, 2.65 + v), 0.12, n=22, fill=ANALYTE, color=None)
    for u in (-0.4, 0.0, 0.4):
        square(c, 12.35 + u, 2.83)
    c.circle((12.35, 3.4), 0.12, n=22, fill=ANALYTE, color=None)
    cross_small(c, 12.35, 3.4, 0.2)
    go(c, (5.45, 3.65), (3.4, 3.65), color=F_INK)
    go(c, (8.0, 3.65), (8.85, 3.65), color=TITRANT)
    c.text((2.1, 5.7), STRUT + "\\textbf{hide it}", color=F_INK)
    c.text((6.73, 5.7), STRUT + "\\textbf{analyte and neighbour}")
    c.text((11.2, 5.7), STRUT + "\\textbf{take it out}", color=TITRANT)
    c.text((11.28, 3.65), "$+$")
    lines(c, 2.2, 1.0, ("nothing leaves the glass", "needs a mask that takes", "\\emph{only} the neighbour"), color=F_INK)
    lines(c, 11.2, 1.0, ("the neighbour is gone", "some of the analyte goes with it", "needs time, and a known recovery"), color=TITRANT)
