"""P1, Chapter 3, fig:lim-problem-carbonates. The gas of 10.00 g of a mixture of two carbonates, for each share."""

from _p1_03 import CO2, molar

from chb.figlib import figure
from chb.figlib import physics as ph

ENDS = [10.00 / molar(s) * molar("CO2") for s in ("Na2CO3", "NaHCO3")]
assert [round(e, 2) for e in ENDS] == [4.15, 5.24]


@figure("p1-03-problem-carbonates", size=(4.6, 2.5), kind="graph", aspect="auto",
        alt="A graph of the mass of carbon dioxide against the share of baking soda in the mixture, 0 to 100 percent. A "
            "straight line from 4.15 g, all washing soda, to 5.24 g, all baking soda.")
def problem_carbonates(c):
    ph.plot_frame(c, 0, 108, 4.0, 5.45, xticks=[0, 20, 40, 60, 80, 100], yticks=[4.0, 4.25, 4.5, 4.75, 5.0, 5.25],
                  x="\\mathrm{baking\\ soda}", xunit="\\%", y="m(\\mathrm{CO_2})", yunit="g")
    c.segment((0, ENDS[0]), (100, ENDS[1]), color=CO2, width=1.6)
    for x, y in zip((0, 100), ENDS, strict=True):
        c.point((x, y), color=CO2, r=2.2)
    c.text((4, 4.1), "all washing soda, 4.15 g", pos="right", color=CO2)
    c.text((93, 5.33), "all baking soda, 5.24 g", pos="left", color=CO2)
