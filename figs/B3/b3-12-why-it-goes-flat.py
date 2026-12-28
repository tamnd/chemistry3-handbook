"""B3, Chapter 12, fig:pcr-goes-flat. A model: 1000 patterns, 1e13 primers of each kind. In each cycle the share P / (P + 10 N) of the double strands is copied, where P are the primers that are left and N the copies. Invented numbers."""

import math

from _b3 import DNA, GREY, WRONG, note
from _b3_01 import plot, words
from _b3_12 import page
from chb.figlib import FULL, figure


def run(n=45, patterns=1e3, primers=1e13, weight=10):
    copies, left, out = patterns, primers, []
    for _ in range(n + 1):
        share = left / (left + weight * copies)
        out.append((copies, share))
        new = min(left, share * copies)
        copies, left = copies + new, left - new
    return out


@figure("b3-12-why-it-goes-flat", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two graphs against the cycle from 0 to 45. On the left the copies on a log scale: a dashed line climbs on for ever, the line of the model leaves it near cycle 27 and stays below ten to the thirteenth. On the right the share of strands that a primer gets first: it is 1 until cycle 24 and falls to a few hundredths at cycle 40.")
def goes_flat(c):
    page(c, FULL, 2.8)
    rows = run()
    ticks = [0, 10, 20, 30, 40]
    at = plot(c, 1.2, 1.2, 5.2, 4.9, (0, 45), (3, 15), ticks, [3, 6, 9, 12, 15], "cycle", "copies", ywords=["1000", "$10^6$", "$10^9$", "$10^{12}$", "$10^{15}$"])
    c.segment(at(0, 3), at(39.8, 3 + 39.8 * math.log10(2)), color=GREY, width=1.2, dash="dashed")
    c.segment(at(0, 13), at(45, 13), color=WRONG, width=0.9)
    words(c, at(1, 0)[0], at(0, 13.55)[1], "all primers", "right", WRONG)
    c.path([at(n, math.log10(v)) for n, (v, _) in enumerate(rows)], color=DNA, width=1.8)
    words(c, at(12, 0)[0], at(0, 9.3)[1], "doubling", colour=GREY)
    at = plot(c, 8.1, 1.2, 5.2, 4.9, (0, 45), (0, 1.05), ticks, [0, 0.5, 1], "cycle", "share that finds a primer")
    c.path([at(n, s) for n, (_, s) in enumerate(rows)], color=DNA, width=1.8)
    note(c, 6.35, 1.65)
