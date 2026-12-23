"""A1, Chapter 2, fig:sep-mask-or-remove. A neighbour is hidden in the same glass, or it goes out as a solid; what each way costs."""

from _a1_02 import ANALYTE, MATRIX, STRUT, TITRANT, W, WATER, cross_small, cup, go, lines, page, tint

from chb.figlib import FULL, figure

H = 2.75
F_INK = "#0F6868"


def square(c, x, y, a=0.13):
    c.polygon([(x - a, y - a), (x + a, y - a), (x + a, y + a), (x - a, y + a)], fill=MATRIX, color=None)


SPOTS = ((-0.55, 0.45), (0.05, 0.3), (0.6, 0.55), (-0.25, 0.95), (0.4, 1.05))
GREY_SPOTS = ((-0.6, 1.3), (0.15, 0.68), (0.68, 1.35))


@figure("a1-02-mask-or-remove", size=(FULL, H), aspect="auto", kind="drawing",
        alt="In the middle a cup with five blue dots and three grey squares. To the left the mask: the same five dots and three squares, each square with a hood. To the right the separation: a cup "
            "with four blue dots, and a second one with the three squares and one lost blue dot. Below: what each way needs and costs.")
def ways(c):
    page(c, FULL, H)
    for x in (2.1, 6.73, 10.1, 12.35):
        w = 2.1 if x < 12 else 1.7
        cup(c, x, 3.2, w=w, h=2.1, level=0.82, colour=WATER)
    for x in (2.1, 6.73):
        for u, v in SPOTS:
            c.circle((x + u, 3.2 + v), 0.12, n=22, fill=ANALYTE, color=None)
        for u, v in GREY_SPOTS:
            square(c, x + u, 3.2 + v)
            if x < 3:
                c.arc((x + u, 3.2 + v - 0.02), 0.25, -20, 200, color=F_INK, width=3.0)
    for u, v in SPOTS[:4]:
        c.circle((10.1 + u, 3.2 + v), 0.12, n=22, fill=ANALYTE, color=None)
    for u in (-0.4, 0.0, 0.4):
        square(c, 12.35 + u, 3.38)
    c.circle((12.35, 3.95), 0.12, n=22, fill=ANALYTE, color=None)
    cross_small(c, 12.35, 3.95, 0.2)
    go(c, (5.45, 4.2), (3.4, 4.2), color=F_INK)
    go(c, (8.0, 4.2), (8.85, 4.2), color=TITRANT)
    c.text((2.1, 6.25), STRUT + "\\textbf{hide it}", color=F_INK)
    c.text((6.73, 6.25), STRUT + "\\textbf{analyte and neighbour}")
    c.text((11.2, 6.25), STRUT + "\\textbf{take it out}", color=TITRANT)
    c.text((11.28, 4.2), "$+$")
    lines(c, 2.2, 1.6, ("nothing leaves the glass", "needs a mask that takes", "\\emph{only} the neighbour"), color=F_INK)
    lines(c, 11.2, 1.6, ("the neighbour is really gone", "some of the analyte goes with it", "needs time, and a known recovery"), color=TITRANT)
    assert W and tint
