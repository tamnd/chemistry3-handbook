"""P2, Chapter 1, fig:eqp-summary-three-views. The chapter on one picture: the scale, the particles, the account."""

from _p2_01 import CO2, SODA, XI, Larger, reading, scale, tumbler

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib.particles import Vessel

ALT = ("Three panels. What you see: a glass on a scale before and after, 300.0 g and 295.0 g. What the particles do: 4 "
       "hydrogen ions and 4 hydrogencarbonate ions above, 4 carbon dioxide and 4 water below. What the symbols say: the "
       "equation, A nu = 0, n = n0 + nu xi, and a graph of falling soda and rising carbon dioxide.")
O = 0.78
SHAPES = {"HCO3-": [("C", 0, 0), ("O", 0, O), ("O", -0.866 * O, -0.5 * O), ("O", 0.866 * O, -0.5 * O),
                    ("H", 0.866 * O + 0.62, -0.5 * O + 0.24)]}
BEFORE, AFTER = {"H+": 4, "HCO3-": 4}, {"CO2": 4, "H2O": 4}
assert ch.react(BEFORE, {"H+": 4, "HCO3-": 4}, AFTER) == AFTER


@figure("p2-01-summary-three-views", size=(FULL, 2.45), panels=3, alt=ALT, kind="three-views")
def summary_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    for x, words, t, bubbles in ((2.4, "before", 0, 0), (7.6, "after", 120, 0)):
        big = Larger(see, 1.5, (x, 1.9))
        tumbler(big, 0, scale(big, 0, 0, ""), w=1.7, bubbles=bubbles)
        see.text((x, 7.6), words)
        see.text((x, 1.2), f"{reading(t):.1f} g")

    ch.fill(do, Vessel((0.3, 5.3, 9.7, 9.4)), BEFORE, r=0.42, seed=6, shapes=SHAPES, gap=0.2)
    ch.fill(do, Vessel((0.3, 0.2, 9.7, 4.0)), AFTER, r=0.42, seed=4, gap=0.2)
    do.arrow((5, 5.2), (5, 4.1), width=1.2)

    symbols.label((5, 8.8), ch.terms({"H+": 1, "HCO3-": 1}) + r" \rightarrow " + ch.terms({"CO2": 1, "H2O": 1}), pos="center")
    symbols.label((5, 7.6), "A\\nu = 0", pos="center")
    symbols.label((5, 6.4), "n = n_0 + \\nu\\,\\xi", pos="center")
    x0, y0, w, h = 1.6, 1.1, 6.6, 4.2
    n0, end = 3 * XI, XI
    symbols.arrow((x0, y0), (x0 + w + 1.0, y0), width=0.8)
    symbols.arrow((x0, y0), (x0, y0 + h + 0.4), width=0.8)
    symbols.label((x0 + w + 1.15, y0), "\\xi", pos="right", gap=0)
    symbols.label((x0 - 0.25, y0 + h), "n", pos="left", gap=0)
    k = (h - 0.4) / n0
    symbols.segment((x0, y0 + k * n0), (x0 + w, y0 + k * (n0 - 3 * end)), color=SODA, width=1.4)
    symbols.segment((x0, y0), (x0 + w, y0 + k * 3 * end), color=CO2, width=1.4)
    symbols.label((x0 + 1.0, y0 + h - 0.35), ch.tex("NaHCO3"), pos="right", gap=0, color=SODA)
    symbols.label((x0 + w + 0.1, y0 + h - 0.35), ch.tex("CO2"), pos="right", gap=0, color=CO2)
    symbols.label((x0 + w, y0 - 0.6), "\\xi_{\\mathrm{max}}", pos="center")
