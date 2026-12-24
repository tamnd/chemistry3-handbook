"""P7, Chapter 5, fig:nst-two-borders. The two electrodes of the cell with one acid."""

import math

from _p7 import STRUT, page
from _p7_05 import AGCL, G, graph, ln_gamma, say

from chb.figlib import FULL, figure


def rungs(m):
    """(hydrogen, silver chloride) in mV; each ion gets the mean activity coefficient."""
    s = G * (math.log(m) + ln_gamma(m))
    return s, AGCL - s


assert [round(v) for v in rungs(0.1)] == [-65, 288] and [round(v) for v in rungs(0.01)] == [-121, 343]


@figure("p7-05-two-borders", size=(FULL, 3.1), kind="graph",
        alt="Two scales of the potential. With 0.1 moles of acid hydrogen stands at -65 millivolts and silver chloride at 288, 353 apart. With 0.01 moles hydrogen stands at "
            "-121 and silver chloride at 343, 464 apart.")
def borders(c):
    page(c, FULL, 3.1)
    f = graph(c, (0, 10), (-200, 400), (1.6, 0.9, 13.1, 6.7), (), (-100, 0, 100, 200, 300, 400), "", "potential, mV", up=0.3)
    c.segment(f(0, 0), f(10, 0), width=0.6, dash="dotted", color="muted")
    for x, m in ((1.4, 0.1), (6.5, 0.01)):
        low, high = rungs(m)
        for v, words, side in ((low, "hydrogen", "below"), (high, "silver chloride", "above")):
            c.segment(f(x, v), f(x + 2.6, v), width=2.2, color="accent" if v > 0 else "ink")
            say(c, f(x + 1.3, v), f"{words}: {v:.0f}".replace("-", "−"), pos=side, gap=3, color="accent" if v > 0 else "ink")
        c.arrow(f(x + 1.3, low + 8), f(x + 1.3, high - 8), width=1.0, both=True)
        say(c, f(x + 1.4, 115), f"{high - low:.0f} mV", gap=2)
        c.text((f(x + 1.3, 0)[0], 0.45), STRUT + f"{m:g} mol/kg of acid")
    for v0, v1, ink in ((rungs(0.1)[0], rungs(0.01)[0], "ink"), (rungs(0.1)[1], rungs(0.01)[1], "accent")):
        c.segment(f(4.0, v0), f(6.5, v1), width=0.8, dash="dashed", color=ink)
