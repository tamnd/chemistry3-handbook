"""P2, Chapter 8, fig:pro-short-formula-error. How far the short formula is from the right answer."""

import math

from _p2_08 import KA, weak_h

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


def error(conc):
    """The part by which sqrt(Ka c) is too high, in percent; below 0 it is too low."""
    return 100 * (math.sqrt(KA * conc) / weak_h(conc) - 1)


def bound(ratio):
    """What the text proves for the case without the ions of water, in percent; ratio is c/Ka."""
    e = 0.5 / math.sqrt(ratio)
    return 100 * (e + e * e / 2)


assert round(error(0.10), 1) == 0.7 and round(error(0.0010), 1) == 6.8 and round(error(0.0100), 1) == 2.1
assert all(error(KA * 10 ** (k / 10)) < bound(10 ** (k / 10)) for k in range(0, 60))


@figure("p2-08-short-formula-error", size=(0.85 * FULL, 2.6), kind="graph", aspect="auto",
        alt="The error of the short formula in percent against the ratio of concentration and acid constant, from 10 to "
            "100,000. It falls from 17 percent at 10 over 5 percent at 100 to 0.7 percent at 5800. A dashed line marks 5 "
            "percent, and two points mark ethanoic acid of 0.0010 and of 0.10 moles in a litre.")
def short_formula_error(c):
    pl.plot_frame(c, 1, 5, 0, 20, x="c/K_\\mathrm{a}", y="\\text{error of } h", yunit="\\%", xticks=range(1, 6),
                  xticklabels=[f"10^{{{k}}}" if k > 1 else "10" for k in range(1, 6)], yticks=(0, 5, 10, 15, 20))
    c.segment((1, 5), (5, 5), color="muted", width=0.8, dash="dashed")
    c.curve([(1 + k / 50, error(KA * 10 ** (1 + k / 50))) for k in range(201)], color="accent", width=1.6)
    for conc, words in ((0.0010, "0.0010 mol/L: 6.8\\,\\%"), (0.10, "0.10 mol/L: 0.7\\,\\%")):
        p = (math.log10(conc / KA), error(conc))
        c.point(p, color="ink", r=2.8)
        c.text(p, words, pos="above right", tick=True, gap=3)
    c.text((4.95, 5.2), "5\\,\\%", pos="above left", tick=True, gap=1, color="muted")
