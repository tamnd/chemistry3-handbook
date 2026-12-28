"""M1, One page of before, fig:m1-one-page-of-before. Three pictures from earlier volumes: a partner that changes, two terms with two signs, and a
bath with a tap and a drain."""

import math

from _m1_00 import GREY, ONE, RADICAL, STRUT, THREE, TWO, page, tint

from chb.figlib import FULL, figure

HEAT, FREEDOM = -70.0, -0.104                                  # kJ/mol and kJ/(mol K): styrene from the pure liquid, Table E


@figure("m1-00-one-page-of-before", size=(FULL, 2.15), kind="drawing",
        alt="Three pictures. First: a round partner sits at a carbonyl group, a square partner comes, and after the arrow the square sits there and the round one leaves. Second: a line of delta G against temperature that rises from below zero to above zero. "
            "Third: a bath with a tap above and an open drain below, and the level stands still.")
def before(c):
    page(c, FULL, 2.15)
    xs = (2.15, 6.8, 11.3)
    for x, one, two in zip(xs, ("a carbonyl changes", "heat pulls one way,", "a bath with a tap"), ("its partner", "freedom the other", "and an open drain"), strict=True):
        c.text((x, 0.8), STRUT + one, gap=0)
        c.text((x, 0.34), STRUT + two, gap=0)

    for k, (y, ink, gone) in enumerate(((4.4, ONE, TWO), (2.15, TWO, ONE))):               # the acyl group, before and after
        x = xs[0] - 0.75
        c.segment((x - 0.75, y - 0.35), (x, y), color="ink", width=1.4)
        for d in (-0.05, 0.05):
            c.segment((x + d, y + 0.05), (x + d, y + 0.5), color="ink", width=1.2)
        c.text((x, y + 0.72), "O", gap=0)
        c.segment((x, y), (x + 0.6, y - 0.28), color="ink", width=1.4)
        c.text((x - 0.95, y - 0.42), "R", gap=0)
        for at, colour in (((x + 0.78, y - 0.36), ink), ((x + 2.25, y - 0.1), gone)):
            if colour == ONE:
                c.circle(at, 0.2, fill=ONE, color=ONE, width=1.0)
            else:
                c.polygon([(at[0] - 0.19, at[1] - 0.19), (at[0] + 0.19, at[1] - 0.19), (at[0] + 0.19, at[1] + 0.19), (at[0] - 0.19, at[1] + 0.19)], fill=tint(TWO, 0.6), color=TWO, width=1.2)
        c.text((x + 1.55, y - 0.22), "+", gap=0)
        if k == 0:
            c.arrow((xs[0], y - 0.85), (xs[0], y - 1.3), color=GREY, width=1.2)

    x0, w, zero, unit = xs[1] - 1.55, 3.3, 3.2, 0.036                                     # the line of dG from 0 to 900 K; 1 kJ/mol is `unit` cm
    c.segment((x0, zero), (x0 + w, zero), color=GREY, width=0.9)
    c.arrow((x0, 1.35), (x0, 5.0), color="ink", width=0.9)
    a, b = HEAT, HEAT - 1100 * FREEDOM
    c.segment((x0, zero + 0.72 * unit * a), (x0 + w, zero + 0.72 * unit * b), color=THREE, width=1.8)
    cut = x0 + w * (HEAT / FREEDOM) / 1100
    c.circle((cut, zero), 0.09, fill="white", color=THREE, width=1.4)
    c.text((x0 + 0.12, 4.85), r"$\Delta G$", pos="right", gap=0)
    c.text((x0 + w, zero - 0.28), r"$T$", pos="left", gap=0)
    c.text((x0 + 0.35, 1.45), STRUT + "it goes by itself", pos="right", size="small", color="mutedtext", gap=0)
    c.text((x0 + w - 1.35, 4.45), STRUT + "it does not", pos="left", size="small", color="mutedtext", gap=0)

    x = xs[2] - 0.05                                                                      # the bath
    c.polygon([(x - 1.45, 2.05), (x + 1.45, 2.05), (x + 1.45, 3.15), (x - 1.45, 3.15)], fill="#D6E6F3", color=None)
    c.path([(x - 1.45, 3.9), (x - 1.45, 2.05), (x + 0.75, 2.05)], color=GREY, width=1.8)
    c.path([(x + 1.15, 2.05), (x + 1.45, 2.05), (x + 1.45, 3.9)], color=GREY, width=1.8)
    c.path([(x - 1.75, 4.55), (x - 0.75, 4.55), (x - 0.75, 4.25)], color=GREY, width=3.0)
    c.arrow((x - 0.75, 4.1), (x - 0.75, 3.3), color=ONE, width=1.8)
    c.arrow((x + 0.95, 2.35), (x + 0.95, 1.4), color=RADICAL, width=1.8)
    c.path([(x - 1.45 + 2.9 * k / 60, 3.15 + 0.03 * math.sin(k / 2)) for k in range(61)], color=ONE, width=1.0)
    c.text((x - 0.12, 3.42), STRUT + "it stands", pos="right", size="small", color="mutedtext", gap=0)
