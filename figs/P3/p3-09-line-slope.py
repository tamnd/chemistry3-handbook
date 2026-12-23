"""P3, Chapter 9, fig:ice-slope-moves. Four borders with their true slopes, each drawn from its own starting point."""

from _p3_09 import ATM, ICE, MATTER, STEAM, T0, TB, WORK, draw, dot, graph, page, words

from chb.figlib import FULL, figure

ICE_MELTS = -6010 / (T0 * 1.634e-6) / 1e6                 # MPa/K
NITRATE = -ATM / 0.0148 / 1e6                             # Findlay 1904: 1 atm moves the change by -0.0148 K
ORGANIC = ATM / 0.03 / 1e6                                # the mean of his organic solids: 0.03 K for 1 atm
BOILS = 40650 / (TB * (30.12 - 0.0188) * 1e-3) / 1e6


@figure("p3-09-line-slope", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Pressure against temperature, both counted from the start of each line. Ice to water leans steeply to the left, ammonium nitrate less steeply to the left, an organic solid to the right, and water to steam is flat on this scale.")
def slopes(c):
    page(c, FULL, 3.1)
    assert round(ICE_MELTS, 1) == -13.5 and round(NITRATE, 1) == -6.8 and round(ORGANIC, 1) == 3.4 and round(BOILS, 4) == 0.0036, (ICE_MELTS, NITRATE, ORGANIC, BOILS)
    f = graph(c, (-1.5, 3), (0, 15), (1.35, 1.15, 8.7, 7.1), (-1, 0, 1, 2, 3), (0, 5, 10, 15), "change of temperature in K", "change of pressure in MPa", left=1.2)
    draw(c, f, [(0, 0), (-1, -ICE_MELTS)], ICE, 2.6)
    draw(c, f, [(0, 0), (-1.5, -1.5 * NITRATE)], MATTER, 2.6, "dash dot")
    draw(c, f, [(0, 0), (3, 3 * ORGANIC)], WORK, 2.6, "dashed")
    draw(c, f, [(0, 0), (3, 3 * BOILS)], STEAM, 3.2)
    dot(c, f(0, 0), "ink", 0.09)
    for k, (col, a, b) in enumerate(((ICE, "ice to water", r"$-13.5$ MPa/K"), (MATTER, "ammonium nitrate, two solids", r"$-6.8$ MPa/K"),
                                     (WORK, "an organic solid melts", r"$+3.4$ MPa/K"), (STEAM, "water to steam", r"$+0.0036$ MPa/K"))):
        y = 6.8 - 1.45 * k
        c.path([(9.0, y - 0.42), (9.75, y - 0.42)], color=col, width=2.6, dash=("solid", "dash dot", "dashed", "solid")[k])
        words(c, 9.0, y, a, col, pos="right", size="small")
        words(c, 9.95, y - 0.44, b, pos="right", size="small")
