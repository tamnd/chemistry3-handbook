"""F7, Chapter 12, fig:brk-help. The energy of a shape with two levels that mix, for three distances of the levels."""

import math

from _f7_12 import DARK, GREY, MIRROR, TURN, VIOLET, line, marble, page, plot, tie

from chb.figlib import FULL, figure

L, K = 1.0, 1.0
CASES = ((1.6, TURN, "a valley"), (1.0, MIRROR, "flat"), (0.4, VIOLET, "a top"))


@figure("f7-12-two-levels-that-help-each-other", size=(FULL, 3.4), kind="graph",
        alt="Left, two levels at plus and minus delta, joined by the word mix. The lower one goes down and the upper one goes up. Right, the energy over the shift q for three distances. For delta = 1.6 the curve has one valley in the middle, for delta = 1 its bottom is flat, and for delta = 0.4 it has a top in the middle and a valley on each side at about 0.92.")
def help_each_other(c):
    page(c, FULL, 3.4)
    for s in (1, -1):
        c.segment((0.65, 4.5 + 1.0 * s), (1.55, 4.5 + 1.0 * s), color=DARK, width=2.0)
        c.segment((2.55, 4.5 + 1.6 * s), (3.45, 4.5 + 1.6 * s), color=TURN, width=2.4)
        tie(c, (1.6, 4.5 + s), (2.5, 4.5 + 1.6 * s))
        c.label((1.1, 4.5 + 1.0 * s + 0.33 * s), r"+\Delta" if s > 0 else r"-\Delta", pos="center", size="small")
    c.arrow((1.1, 3.7), (1.1, 5.3), color=GREY, width=1.1, both=True)
    c.text((1.25, 4.5), "far or near", pos="right", gap=0, size="small", color="mutedtext")
    c.text((1.1, 1.9), "q = 0", size="small", tick=True)
    c.text((3.0, 1.9), "after a shift", size="small", tick=True)
    p = plot(c, (5.2, 0.7), (10.6, 7.9), (-2.1, 2.1), (-1.85, 0.5), "", "E")
    c.label((10.5, p(0, 0)[1] + 0.32), "q", pos="center", size="small")
    for d, color, word in CASES:
        def e(q, d=d):
            return K * q * q / 2 - math.sqrt(d * d + L * L * q * q)
        line(c, p, e, -2.0, 2.0, color=color, width=2.4)
        soft = K - L * L / d
        assert (soft > 1e-9) == (word == "a valley") and (soft < -1e-9) == (word == "a top")
        if soft < 0:
            q0 = math.sqrt(L * L / K ** 2 - d * d / L ** 2)
            assert e(q0) < min(e(q0 - 0.01), e(q0 + 0.01))
            for s in (1, -1):
                marble(c, p(s * q0, e(q0)), color=color)
        else:
            marble(c, p(0, e(0)), color=color)
        c.label((10.75, p(0, e(2.0))[1]), rf"\Delta = {d:g}", pos="right", gap=0, size="small", color=color)
        c.text((12.2, p(0, e(2.0))[1]), word, pos="right", gap=0, size="small", color=color)
