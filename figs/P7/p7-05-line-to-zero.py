"""P7, Chapter 5, fig:nst-line-to-zero. What is left of the voltage with three theories."""

import math

from _p7 import measured, page
from _p7_05 import AGCL, G, PAGE, ROWS, graph, ln_gamma, say

from chb.figlib import FULL, MARK, figure

REST = {a: [PAGE[m, 25] + 2 * G * (math.log(m) + ln_gamma(m, 25, a)) for m in ROWS] for a in (None, 0, 0.5)}
assert [round(v, 2) for v in REST[0][:3]] == [222.23, 222.14, 221.88] and round(REST[0.5][0], 2) == 222.32


def lead(m, a):
    """A line to lead the eye: the same rest, if the true cloud had a size of 0.60 nm."""
    return AGCL + 2 * G * ((ln_gamma(m, 25, a) if m else 0) - (ln_gamma(m, 25, 0.6) if m else 0))


assert all(abs(lead(m, a) - v) < 0.35 for a in REST for m, v in zip(ROWS, REST[a], strict=True))


@figure("p7-05-line-to-zero", size=(FULL, 3.1), kind="graph",
        alt="What is left of the voltage against the molality from 0 to 0.1. Without a cloud the dots rise from 224 to 234 millivolts and bend steeply at the left edge. With the limiting "
            "law they fall to 215 nearly in a line. With a size of 0.50 nanometres they stay between 222.3 and 221.4. All run to one point at zero, 222.3.")
def zero(c):
    page(c, FULL, 3.1)
    f = graph(c, (0, 0.105), (212, 236), (1.6, 1.3, 10.6, 7.0), (0, 0.02, 0.04, 0.06, 0.08, 0.1), (215, 220, 225, 230, 235), "molality, mol/kg", "what is left of the voltage, mV")
    xs = [0.1 * (k / 100) ** 2 for k in range(101)]
    for a, words, ink in ((None, "no cloud", "ink"), (0.5, "size 0.50 nm", "accent"), (0, "limiting law", "ink")):
        f.curve((xs, [lead(x, a) for x in xs]), width=0.9, color=ink, dash="solid" if a == 0.5 else "dashed")
        measured(c, [f(m, v) for m, v in zip(ROWS, REST[a], strict=True)], colour=ink)
        say(c, f(0.1, REST[a][-1]), words, gap=6, color=ink)
    c.circle(f(0, AGCL), 0.15, width=1.2, color="accent", layer=MARK)
    say(c, f(0.004, 218.4), r"$E^\circ$", pos="right", gap=0, color="accent")
    c.arrow(f(0.0045, 219.2), f(0.0009, 221.6), width=0.8, color="accent")
