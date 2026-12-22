"""F4, Chapter 4, fig:cpx-lab-build. An arm, and three steps to a model with six arms, to scale."""

import math

from _f4_tags import COUNT, MARK, STRUT, page

from chb.figlib import FULL, figure, tint

COLOURS = "real"
WOOD, CLAY, SMALL = "#D9B26F", "#8C5A3C", "#64748B"
K = 0.0225                                          # cm of the drawing for one mm
PICK, BIG, LITTLE, IN_BIG, IN_LITTLE = 65, 25, 12, 10, 5
REACH = BIG / 2 - IN_BIG + PICK - IN_LITTLE + LITTLE / 2       # from the middle of the metal to the middle of a small ball
assert REACH == 68.5 and IN_BIG < BIG / 2
DEEP = (0.60, 0.36)                                 # how far an arm to the back goes to the right and up


def arm(c, x, y, u, v, front=True, free=False):
    """A toothpick from the metal at (x, y) along (u, v), with its small ball. free leaves the metal away and shows the point."""
    a, b = BIG / 2 - (IN_BIG if free else 0), BIG / 2 - IN_BIG + PICK - IN_LITTLE
    n = math.hypot(u, v)
    c.segment((x + a * K * u, y + a * K * v), (x + b * K * u, y + b * K * v), color=WOOD, width=3.0 * (1 if front else 0.8))
    c.circle((x + REACH * K * u, y + REACH * K * v), LITTLE / 2 * K * (0.88 if n < 0.9 and not front else 1), fill=tint(SMALL, 0.45),
             color="ink", width=0.8)


def metal(c, x, y):
    c.circle((x, y), BIG / 2 * K, fill=tint(CLAY, 0.45), color="ink", width=0.9)


@figure("f4-04-lab-build", size=(FULL, 1.95), aspect="auto", kind="apparatus",
        alt="Four steps. (a) A small ball of clay lies on a mat with a toothpick upright in it, and two marks show that the fingers "
            "hold it at the middle. (b) A large ball with one arm to the left and one to the right. (c) A third arm points up, and the "
            "corner of a sheet of paper fits between it and the right arm. (d) A model with six arms, each with a small ball at its end.")
def lab_build(c):
    page(c, FULL, 1.95)
    y = 2.95
    # (a) the arm, on the mat
    x, low = 0.95, 1.6
    c.segment((x - 0.8, low), (x + 0.95, low), color="muted", width=2.2)
    foot = low + (LITTLE - IN_LITTLE) * K
    top = foot + PICK * K
    c.polygon([(x - 0.045, foot), (x + 0.045, foot), (x + 0.045, top - 0.22), (x, top), (x - 0.045, top - 0.22)], fill=WOOD, color=WOOD,
              width=0.6)
    c.circle((x, low + LITTLE / 2 * K), LITTLE / 2 * K, fill=tint(SMALL, 0.45), color="ink", width=0.8)
    mid = (foot + top) / 2
    for s in (-1, 1):
        c.segment((x + s * 0.55, mid), (x + s * 0.1, mid), color=MARK, width=1.4, arrow="->")
    c.text((x + 0.72, mid), "fingers", pos="right", gap=0, color=MARK, size="footnotesize")
    c.text((x + 0.2, top - 0.05), "point", pos="right", gap=0, color=COUNT, size="footnotesize")
    c.text((x + 0.35, low + 0.22), "5 mm", pos="right", gap=0, color="muted", size="footnotesize")
    # (b) two arms, (c) the third, (d) all six
    for k, x in enumerate((4.5, 8.1, 11.65)):
        if k == 2:
            arm(c, x, y, *DEEP, front=False)
        if k == 1:
            o = BIG / 2 * K * 1.03
            c.polygon([(x + 0.06, y + 0.06), (x + 1.15, y + 0.06), (x + 1.15, y + 1.15), (x + 0.06, y + 1.15)], fill=tint(MARK, 0.88), color=MARK,
                      width=0.9)
            c.text((x + 0.68, y + 0.74), "paper", color=MARK, size="footnotesize")
        ways = [(-1, 0), (1, 0)] + ([(0, 1)] if k else []) + ([(0, -1)] if k == 2 else [])
        for u, v in ways:
            arm(c, x, y, u, v)
        metal(c, x, y)
        if k == 2:
            arm(c, x, y, -DEEP[0], -DEEP[1])
    for x, name in ((0.95, "(a)"), (4.5, "(b)"), (8.1, "(c)"), (11.65, "(d)")):
        c.text((x, 0.4), STRUT + name)
