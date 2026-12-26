"""B1, Chapter 9, fig:inh-check-which. An enzyme without a brake and with the brakes A and B: which sits where?"""

from _b1 import page
from _b1_03 import graph
from _b1_08 import law, line, plain, say
from _b1_09 import BRAKE, FREE
from chb.figlib import FULL, figure

CURVES = ((10, 2, FREE, "dashed", "without a brake"), (5, 2, "#1D4ED8", "solid", r"with \textit{A}"), (10, 6, BRAKE, "solid", r"with \textit{B}"))


@figure("b1-09-check-which-brake", size=(FULL, 2.9), kind="graph",
        alt="The rate in micromoles per litre and minute against the substrate up to 40 mmol/L. The dashed curve without a brake climbs towards 10 and stands at 5 above 2 mmol/L. Curve A climbs towards 5 and stands at 2.5 above 2 mmol/L. "
            "Curve B stands at 5 above 6 mmol/L and at 8.7 at the right end.")
def draw(c):
    page(c, FULL, 2.9)
    at = graph(c, 1.35, 1.35, 9.3, 5.0, (0, 40), (0, 10.5), (0, 2, 6, 10, 20, 30, 40), (0, 2.5, 5, 7.5, 10), "substrate in mmol/L", "rate in µmol/(L min)", fx=plain, fy=plain)
    for top, km, ink, dash, words in CURVES:
        line(c, at, lambda s, k=km, r=top: law(s, k, r), 0, 40, ink, 2.2, dash, power=2)
        say(c, (at(40, 0)[0] + 0.15, at(0, law(40, km, top))[1]), words, "right", ink)
