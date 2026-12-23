"""S15, Chapter 7, fig:run-walk-over-the-corner. The still of the moving figure walk-over-the-corner: 2, 3.51 and 5 g of soda."""

from _s15 import COUNTS, MARK, STRUT, WATER, page
from _s15_07 import CORNER, FLAT, MASS, VINEGAR, Axes, bar, corner, dot, gas

from chb.figlib import FULL, figure

STOPS = ((2.0, "2.0 g"), (CORNER, "3.51 g"), (5.0, "5.0 g"))


@figure("s15-07-walk-over-the-corner", size=(FULL, 2.75), kind="graph",
        alt="Left a graph: grams of CO2 against grams of soda. The line goes from zero up to a corner at 3.51 g and 1.84 g, and then it is flat to 5 g. Three points are marked at 2.0, 3.51 and 5.0 g. "
            "Right, for each point, two bars for what is left in the cup: at 2.0 g 0.0180 mol of acid, at 3.51 g nothing, at 5.0 g 0.0177 mol of soda.")
def f(c):
    page(c, FULL, 2.75)
    ax = Axes(c, 1.15, 1.15, 6.4, 5.0, 5, 2, 0.5, 0.5, 1, 0.5)
    corner(c, ax)
    c.segment(ax.at(CORNER, 0), ax.at(CORNER, FLAT), color=MARK, width=0.9, dash="dashed")
    for k, (g, _) in enumerate(STOPS):
        dot(c, *ax.at(g, gas(g)))
        c.text((ax.x(g) + (0.12 if k == 0 else 0), ax.y(gas(g)) - 0.3 if k == 0 else ax.y(gas(g)) + 0.32), "ABC"[k], color=MARK, pos="right" if k == 0 else "center")
    high = 3.6 / 0.02                              # cm for 1 mol that is left
    for k, (g, words) in enumerate(STOPS):
        x, n = 9.1 + 1.7 * k, g / MASS["NaHCO3"]
        acid, soda = max(VINEGAR - n, 0), max(n - VINEGAR, 0)
        c.segment((x - 0.62, 1.95), (x + 0.62, 1.95), width=1.0)
        if acid > 1e-6:
            bar(c, x - 0.5, 1.95, x + 0.5, 1.95 + high * acid, WATER, dash=True)
            c.text((x, 1.95 + high * acid + 0.62), "acid", color=WATER)
            c.text((x, 1.95 + high * acid + 0.25), f"{acid:.4f}")
        if soda > 1e-6:
            bar(c, x - 0.5, 1.95, x + 0.5, 1.95 + high * soda, COUNTS, dash=True)
            c.text((x, 1.95 + high * soda + 0.62), "soda", color=COUNTS)
            c.text((x, 1.95 + high * soda + 0.25), f"{soda:.4f}")
        if k == 1:
            c.text((x, 2.2), STRUT + "nothing")
        c.text((x, 1.55), STRUT + "ABC"[k], color=MARK)
        c.text((x, 1.05), STRUT + words)
    c.text((10.8, 6.55), STRUT + "left in the cup, mol")
