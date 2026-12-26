"""T2, Chapter 8, fig:eqs-alpha-of-real-pairs. The relative volatility of one computed pair and of two pairs that Zawidzki measured in 1900."""

from _t2 import GREY, MOLECULES, STILL
from _t2_08 import SUGAR, TICKS, boiling_pressure, boils, dot, graph, page, ratio, table, words

from chb.figlib import FULL, figure

TWINS = [(1 - x, 1 / ratio(x, y)) for x, y in table(30) if 0.05 < x < 0.95]
STRANGE = [(x, ratio(x, y)) for x, y in table(28) if 0.05 < x < 0.95]
assert 1.19 < min(a for _, a in TWINS) and max(a for _, a in TWINS) < 1.42 and STRANGE[0][1] > 5
KELVIN = [(k / 20, 273.15 + boils(k / 20)[0]) for k in range(21)]


@figure("t2-08-alpha-of-real-pairs", size=(FULL, 3.25), kind="graph",
        alt="Alpha against the share of the more volatile liquid. A line for benzene and toluene goes from 2.35 to 2.60. Points of "
            "dibromoethane and dibromopropane lie near 1.3. Points of carbon disulfide and acetone fall from 5 through 1 to 0.3.")
def views(c):
    page(c, FULL, 3.25)
    g = graph(c, (1.3, 1.4, 8.6, 6.9), (0, 1), (0, 5.4), TICKS, [0, 1, 2, 3, 4, 5], "share of A in the liquid", r"$\alpha$")
    c.segment(g(0, 1), g(1, 1), color=GREY, width=1.0, dash="dashed")
    c.path([g(x, boiling_pressure(t, "benzene") / boiling_pressure(t, "toluene")) for x, t in KELVIN], color=MOLECULES, width=1.9)
    for x, a in TWINS:
        dot(c, g(x, a), colour=STILL, r=0.075)
    for x, a in STRANGE:
        dot(c, g(x, a), colour=SUGAR, r=0.075)
    words(c, 8.9, 6.4, ["carbon disulfide and", "acetone, measured"], pos="right", colour=SUGAR)
    words(c, 8.9, 4.3, ["benzene and toluene,", "computed"], pos="right", colour=MOLECULES)
    words(c, 8.9, 3.1, ["two dibromoalkanes,", "measured"], pos="right", colour=STILL)
    words(c, 8.9, 1.9, ["dashed: liquid and", "vapour are the same"], pos="right", colour="mutedtext")
