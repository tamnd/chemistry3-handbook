"""M1, Chapter 12, fig:rop-nothing-leaves. The mass before and after, by the step route and by the ring route."""

import math as m

from _m1_12 import FULL, GREY, ONE, THREE, TWO, W, figure, page, panel, ringlet, tint, words


def pan(c, x, y):
    c.segment((x - 1.15, y), (x + 1.15, y), color="ink", width=1.6)
    c.segment((x, y), (x, y - 0.3), color="ink", width=1.2)


def box(c, x, y, colour):
    c.rounded_rect(x - 1.0, y + 0.04, x + 1.0, y + 1.54, 0.1, fill=tint(colour, 0.93), color=colour, width=1.1)


@figure("m1-12-nothing-leaves", size=(FULL, 2.35), kind="apparatus",
        alt="Two balances. Left, the step route: the box with the chains stands higher than the box with the monomers, and drops of water lie beside it, 14 percent of the mass. Right, the ring route: the box with rings and the box with chains stand level.")
def f(c):
    page(c, FULL, 2.35)
    half = W / 2
    for k, (name, drop) in enumerate((("two molecules", 0.42), ("one ring", 0.0))):
        x0 = k * half
        colour = TWO if k == 0 else ONE
        panel(c, x0 + 0.05, 0.75, x0 + half - 0.05, 5.0, colour, 0.96)
        words(c, x0 + half / 2, 5.4, r"\textbf{" + name + "}", colour)
        xm, ym = x0 + half / 2, 1.75
        c.polygon([(xm - 0.4, 0.95), (xm + 0.4, 0.95), (xm, ym)], fill=tint(GREY, 0.6), color=GREY, width=1.0)
        xl, xr, yl, yr = xm - 1.75, xm + 1.75, ym - drop / 2, ym + drop / 2
        c.segment((xl, yl), (xr, yr), color="ink", width=2.2)
        yl, yr = yl + 0.3, yr + 0.3
        pan(c, xl, yl)
        pan(c, xr, yr)
        box(c, xl, yl, colour)
        box(c, xr, yr, colour)
        words(c, xl, 4.55, "before", GREY)
        words(c, xr, 4.55, "after", GREY)
        if k == 0:
            for i in range(9):
                x, y = xl - 0.62 + 0.62 * (i % 3), yl + 0.33 + 0.45 * (i // 3)
                c.segment((x - 0.2, y), (x + 0.2, y), color=TWO if i % 2 else THREE, width=3.0)
            for j in range(3):
                y = yr + 0.33 + 0.45 * j
                for i in range(4):
                    c.segment((xr - 0.8 + 0.4 * i, y), (xr - 0.4 + 0.4 * i, y), color=TWO if (i + j) % 2 else THREE, width=3.0)
            for i in range(4):
                x, y = xm - 0.27 + 0.18 * i, 2.95 + 0.17 * (i % 2)
                c.polygon([(x + 0.075 * m.cos(a), y + 0.075 * m.sin(a)) for a in (0.5 * n for n in range(13))], fill="#38BDF8", color="#0369A1", width=0.7)
        else:
            for i in range(9):
                ringlet(c, (xl - 0.62 + 0.62 * (i % 3), yl + 0.33 + 0.45 * (i // 3)), 0.15)
            for j in range(2):
                y = yr + 0.38 + 0.6 * j
                c.path([(xr - 0.8 + 0.1 * i, y + 0.1 * m.sin(1.25 * i)) for i in range(17 if j == 0 else 13)], color=ONE, width=2.0)
            ringlet(c, (xr + 0.7, yr + 1.25), 0.15)
    words(c, half / 2, 0.35, "the water, 14 \\% of the mass, is outside", GREY)
    words(c, 1.5 * half, 0.35, "chains and the rings that are left", GREY)
