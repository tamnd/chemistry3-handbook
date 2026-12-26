"""B1, Chapter 8, fig:mmk-problem-twice. Four invented curves for the exercise mmk-twice-the-enzyme."""

from _b1 import page
from _b1_03 import graph
from _b1_08 import law, line, say
from chb.figlib import FULL, figure

GREY = (2.0, 5.0)                                         # K_M in mmol/L, r_max in µmol/(L min)
CURVES = (("A", 2.0, 10.0, "#0F6868", "solid"), ("B", 1.0, 5.0, "#DB2777", "dashed"), ("C", 4.0, 10.0, "#1E3A5F", "dash dot"))


@figure("b1-08-problem-twice-the-enzyme", size=(FULL, 3.0), kind="graph",
        alt="Four curves of the rate against the substrate. Two of them, the grey one and B, come near a line at 5; A and C come near a line at 10. The grey curve passes 2.5 at 2 millimoles per litre, B at 1. A passes 5 at "
            "2, C at 4.")
def draw(c):
    page(c, FULL, 3.0)
    at = graph(c, 1.2, 1.35, 11.0, 5.4, (0, 20), (0, 11), range(0, 21, 2), range(0, 11), "substrate in mmol/L", "rate in µmol/(L min)")
    for v in (5, 10):
        c.segment(at(0, v), at(20, v), width=0.9, dash="dotted")
    slope = {n: r / k for n, k, r, _, _ in CURVES}
    assert slope["B"] == slope["A"] and slope["C"] == GREY[1] / GREY[0]
    line(c, at, lambda s: law(s, *GREY), 0, 20, "#9CA3AF", 3.0, power=1.8)
    for name, km, rmax, colour, dash in CURVES:
        line(c, at, lambda s, k=km, r=rmax: law(s, k, r), 0, 20, colour, 2.0, dash, power=1.8)
        say(c, at(20, law(20, km, rmax)), name, colour=colour, gap=5)
    say(c, at(20, law(20, *GREY) - 0.35), "grey", colour="mutedtext", gap=5)
