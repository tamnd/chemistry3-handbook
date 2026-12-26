"""P6, Chapter 12, fig:ups-summary. The chapter in four pictures."""

from _p6_12 import (ENERGY, FACTOR, FULL, GREY, MANY, MARK, SMALL, WAY, arrow, bell, card, chance, cos, grain, page, radians, rect, sin,
                    start, words)

from chb.figlib import figure


@figure("p6-12-summary-wobble-and-work", size=(FULL, 2.4), kind="map",
        alt="Four cards. Count: a window with grains, the square of the spread is the mean. Energy: a restless line, the square of "
        "the spread is k T squared times the heat capacity. Chain: a crooked chain, N times b squared. Work: a bell with a line "
        "below its middle, the mean of the factors gives the free energy.")
def f(c):
    page(c, FULL, 2.4)
    rowsum = (("a count", "$\\sigma^2 = \\langle n\\rangle$", "grains, counted", WAY),
              ("an energy", "$\\sigma_E^2 = kT^2 C_V$", "a heat capacity", ENERGY),
              ("a chain", "$\\langle R^2\\rangle = Nb^2$", "a soft spring", FACTOR), 
              ("the work", "$\\langle\\mathrm{e}^{-w/kT}\\rangle = \\mathrm{e}^{-\\Delta A/kT}$", "a free energy", MANY))
    for i, (a, b, d, color) in enumerate(rowsum):
        x = 0.15 + 3.32 * i
        card(c, x, 0.4, x + 3.18, 5.7, [], color=color, k=0.94)
        words(c, x + 1.59, 5.3, a)
        words(c, x + 1.59, 1.5, b, color=color)
        words(c, x + 1.59, 0.85, d, size=SMALL, color=GREY)
        m = x + 1.59
        if i == 0:
            rect(c, m - 0.9, 2.5, m + 0.9, 4.3, width=1.3)
            for p in ((-0.5, 0.4), (0.2, -0.3), (0.45, 0.5), (1.2, 0.2), (-1.2, -0.5)):
                grain(c, m + p[0], 3.4 + p[1], 0.13)
            arrow(c, (m + 1.1, 3.6), (m + 0.6, 3.5), color=GREY)
        elif i == 1:
            start(6)
            v, pts = 0.0, []
            for j in range(120):
                v = 0.85 * v + 0.75 * (chance() - 0.5)
                pts.append((m - 1.3 + 2.6 * j / 119, 3.4 + v))
            c.segment((m - 1.3, 3.4), (m + 1.3, 3.4), color=GREY, width=0.8, dash="dashed")
            c.path(pts, color=color, width=1.1)
        elif i == 2:
            px, py, pts = m - 1.15, 3.0, [(m - 1.15, 3.0)]
            for t in (70, 150, 60, -20, 50, 120, 20, -50, 30, -80, -130, -60, 10, -40):
                px, py = px + 0.38 * cos(radians(t)), py + 0.38 * sin(radians(t))
                pts.append((px, py))
            c.path(pts, color=color, width=2.0)
            for p in (pts[0], pts[-1]):
                c.circle(p, 0.09, color=color, fill=color, layer=MARK)
        else:
            c.segment((m - 1.3, 2.4), (m + 1.3, 2.4), width=0.9)
            c.path([(m - 1.3 + 2.6 * j / 80, 2.4 + 1.9 * bell(-1.3 + 2.6 * j / 80, 0.25, 0.4)) for j in range(81)], color=color, width=2.0)
            c.segment((m - 0.2, 2.4), (m - 0.2, 4.4), color=FACTOR, width=1.6)
            words(c, m - 0.2, 4.65, "$\\Delta A$", size=SMALL, color=FACTOR)
