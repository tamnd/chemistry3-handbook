"""F3, Chapter 11, fig:man-problem-trillion. A bell with the width of the rule of Horwitz at one part in a million million."""

import math

from _f3_11 import IN, KNOWN, OUT, horwitz, tint

from chb.figlib import WIDE, figure


@figure("f3-11-problem-trillion", size=(WIDE, 1.95), kind="graph",
        alt="A wide bell around 100 percent of the true value. It goes from -300 to 500 percent, and the part to the left of zero is coloured.")
def problem_trillion(c):
    s = horwitz(1e-12)
    assert round(s) == 128

    def p(v):
        return (2.6 + v / 160, 1.45 * math.exp(-0.5 * ((v - 100) / s) ** 2))
    curve = [p(v) for v in range(-300, 501, 8)]
    left = [p(v) for v in range(-300, 1, 6)]
    c.polygon([p(-300), *left, (p(0)[0], 0), (p(-300)[0], 0)], fill=tint(OUT, 0.6), color=tint(OUT, 0.6), width=0.2)
    c.path(curve, color=IN, width=1.4)
    c.segment((p(-300)[0], 0), (p(500)[0], 0), width=0.6)
    for t in (-200, -100, 0, 100, 200, 300, 400):
        c.tick((p(t)[0], 0))
        c.label((p(t)[0], 0), str(t), pos="below", size="footnotesize", tick=True, gap=3)
    c.segment((p(100)[0], 0), (p(100)[0], 1.45), color=KNOWN, width=1.1)
    c.text((p(100)[0], 1.45), "true value", pos="above", color=KNOWN)
    c.text((2.9, -0.45), "result, in percent of the true value", pos="center")
