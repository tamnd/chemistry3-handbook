"""B1, Chapter 8, fig:mmk-check-better. Two invented enzymes whose curves cross at 2 mmol/L."""

from _b1 import PROTEIN, page
from _b1_03 import graph
from _b1_08 import law, line, say
from chb.figlib import FULL, figure

ONE, TWO = (1.0, 10.0), (10.0, 40.0)                      # K_M in mmol/L, r_max in µmol/(L min); invented


@figure("b1-08-check-better-enzyme", size=(FULL, 2.9), kind="graph",
        alt="Two curves of the rate against the substrate from 0 to 40 millimoles per litre. Curve 1 rises fast and is flat near a dashed line at 10. Curve 2 rises slowly, crosses curve 1 at 2, passes 20 at 10 and "
            "goes on towards a dashed line at 40.")
def draw(c):
    page(c, FULL, 2.9)
    at = graph(c, 1.3, 1.35, 11.4, 5.15, (0, 40), (0, 45), range(0, 41, 5), range(0, 41, 5), "substrate in mmol/L", "rate in µmol/(L min)")
    assert abs(law(2, *ONE) - law(2, *TWO)) < 1e-9
    for k, colour, dash in ((ONE, "#7C3AED", "solid"), (TWO, PROTEIN, "solid")):
        c.segment(at(0, k[1]), at(40, k[1]), color=colour, width=1.0, dash="dashed")
        line(c, at, lambda s, k=k: law(s, *k), 0, 40, colour, 2.2, dash, power=2)
    say(c, at(34, 7.0), "enzyme 1", "center", "#7C3AED", gap=0)
    say(c, at(27, 26.5), "enzyme 2", "center", PROTEIN, gap=0)
