"""P3, Chapter 7, fig:pot-gibbs-duhem-as-check. Two columns of a table, measured in two ways, tied by one law."""

from _p3 import page
from _p3_07 import GIBBS, SALT, WATER, fluid, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-07-gibbs-duhem-as-check", size=(FULL, 2.9), kind="drawing",
        alt="Two ways to two columns of one table. On the left a closed flask of salt water with a pressure gauge on its vapour leads to the column for "
            "the water. On the right a beaker with two electrodes and a voltmeter leads to the column for the salt. Between the "
            "columns stands the law: the changes, each times its amount, add up to zero.")
def check(c):
    page(c, FULL, 2.9)
    # the vapour of the water
    fluid(c, 0.5, 4.0, 2.7, 5.1, WATER)
    c.path([(0.5, 4.0), (0.5, 5.9), (1.4, 6.35), (1.4, 6.9)], width=1.1)
    c.path([(0.5, 4.0), (2.7, 4.0), (2.7, 5.9), (1.8, 6.35), (1.8, 6.65), (2.6, 6.65)], width=1.1)
    c.path([(1.4, 6.9), (2.6, 6.9)], width=1.1)
    c.circle((3.1, 6.77), 0.5, width=1.1, fill="white")
    c.arrow((3.1, 6.77), (3.36, 7.08), width=0.9)
    c.text((3.1, 6.55), "$p$", size="footnotesize")
    words(c, (1.6, 3.55), "the vapour", size="footnotesize")
    # a cell with two electrodes
    x = 11.6
    fluid(c, x - 1.1, 4.0, x + 1.1, 5.3, WATER)
    c.path([(x - 1.1, 6.0), (x - 1.1, 4.0), (x + 1.1, 4.0), (x + 1.1, 6.0)], width=1.1)
    for s in (-1, 1):
        c.path([(x + s * 0.6 - 0.1, 4.4), (x + s * 0.6 + 0.1, 4.4), (x + s * 0.6 + 0.1, 6.2), (x + s * 0.6 - 0.1, 6.2)], closed=True, width=0.8,
               fill="#B8BEC8")
        c.path([(x + s * 0.6, 6.2), (x + s * 0.6, 6.85), (x + s * 0.42, 6.85)], width=0.9)
    c.circle((x, 6.85), 0.42, width=1.1, fill="white")
    words(c, (x, 6.85), "V")
    words(c, (x, 3.55), "a voltage", size="footnotesize")
    # the table
    for x0, name, colour in ((4.4, "$\\mu$ of water", GIBBS), (7.6, "$\\mu$ of salt", SALT)):
        c.rounded_rect(x0, 3.7, x0 + 1.9, 6.9, 0.06, color=colour, width=1.0, fill=tint(colour, 0.88))
        c.text((x0 + 0.95, 6.5), name, color=colour, size="footnotesize")
        for k in range(6):
            c.segment((x0 + 0.35, 5.9 - 0.36 * k), (x0 + 1.55, 5.9 - 0.36 * k), color=colour, width=1.4)
    c.arrow((2.9, 4.9), (4.25, 4.9), color="muted", width=1.1)
    c.arrow((10.3, 4.9), (9.65, 4.9), color="muted", width=1.1)
    c.path([(5.35, 3.6), (5.35, 2.7), (8.55, 2.7), (8.55, 3.6)], width=1.2)
    c.segment((6.95, 2.7), (6.95, 2.2), width=1.2)
    c.rounded_rect(3.75, 0.95, 10.15, 2.2, 0.12, color=GIBBS, width=1.0, fill="white")
    c.text((6.95, 1.58), "$n_\\mathrm{A}\\,\\mathrm{d}\\mu_\\mathrm{A} + n_\\mathrm{B}\\,\\mathrm{d}\\mu_\\mathrm{B} = 0$")
    words(c, (6.95, 0.45), "if not, look for the mistake", color="mutedtext")
