"""P1, Chapter 3, fig:lim-furnace-count. Ten grams of iron oxide and ten grams of carbon monoxide, in three rows."""

from _p1_03 import molar

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

ORE, GAS = "#9A3412", "#475569"
LEFT = {"Fe2O3": 1, "CO": 3}
ch.conserved(LEFT, {"Fe": 2, "CO2": 3})
N = {s: 10.0 / molar(s) for s in LEFT}
Q = {s: N[s] / n for s, n in LEFT.items()}
assert {s: round(v, 4) for s, v in N.items()} == {"Fe2O3": 0.0626, "CO": 0.3570}
assert {s: round(v, 4) for s, v in Q.items()} == {"Fe2O3": 0.0626, "CO": 0.1190}
assert round(2 * Q["Fe2O3"] * molar("Fe"), 2) == 6.99

ALT = ("Three pairs of bars for Fe2O3 and CO. Mass: 10.0 g and 10.0 g, equal. Amount: 0.0626 mol and 0.357 mol. Amount "
       "divided by the coefficient: 0.0626 mol and 0.119 mol. The iron oxide has the shorter bar in the last pair.")


@figure("p1-03-furnace-count", size=(FULL, 2.0), panels=3, alt=ALT, kind="graph")
def furnace_count(*panels):
    rows = (("mass (g)", {s: 10.0 for s in LEFT}, 10.0, "{:.1f}"), ("amount (mol)", N, 0.357, "{:.3g}"),
            ("amount / coefficient (mol)", Q, 0.357, "{:.3g}"))
    for i, (c, (words, values, full, form)) in enumerate(zip(panels, rows)):
        c.view(0, 6, -0.7, 5)
        c.segment((0.5, 0), (5.5, 0), width=0.9)
        for x, s, colour in ((0.95, "Fe2O3", ORE), (3.35, "CO", GAS)):
            h = 4.1 * values[s] / full
            c.path([(x, 0), (x + 1.7, 0), (x + 1.7, h), (x, h)], closed=True, color=colour, width=0.9,
                   fill=tint(colour, 0.5))
            c.text((x + 0.85, h + 0.32), form.format(values[s]), color=colour)
            c.label((x + 0.85, -0.4), ch.tex(s), pos="center", color=colour)
        c.caption = words
