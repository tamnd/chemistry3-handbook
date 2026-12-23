"""P3, Chapter 7, fig:pot-check-tenfold. For a question: from 2 to 20 bar on the line of an ideal gas."""

import math

from _p3_07 import GIBBS, log_mu

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

COLOURS = "real"
MARKS = (2, 20)
assert round(log_mu(MARKS[1]) - log_mu(MARKS[0]), 2) == 5.71


@figure("p3-07-check-tenfold", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A straight line of the chemical potential against the logarithm of the pressure, from 0.1 to 100 bar. Two dots "
            "stand at 2 and at 20 bar, with dashed lines to both axes.")
def tenfold(c):
    ph.plot_frame(c, -1, 2, -6, 12, x="p", xunit="bar", y=r"\mu-\mu^\circ", yunit="kJ/mol", xticks=[-1, 0, 1, 2],
                  xticklabels=["0.1", "1", "10", "100"], yticks=[-6, -4, -2, 0, 2, 4, 6, 8, 10, 12])
    c.function(lambda s: log_mu(10 ** s), -1, 2, color=GIBBS, width=1.6)
    for p in MARKS:
        s, m = math.log10(p), log_mu(p)
        c.segment((s, -6), (s, m), color="muted", width=0.7, dash="dashed")
        c.segment((-1, m), (s, m), color="muted", width=0.7, dash="dashed")
        c.point((s, m), r=2.6)
        c.text((s, m), f"{p} bar", pos="below right", gap=5)
