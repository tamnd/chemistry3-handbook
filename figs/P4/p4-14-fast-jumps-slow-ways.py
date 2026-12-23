"""P4, Chapter 14, fig:osc-jumps. The loop runs slowly along two branches of a bent curve and jumps between them."""

import math

from _p4_14 import BACK, GREY, HIDDEN, Q, WIDE, frame, noyes, page, trace

from chb.figlib import figure

LOOP = [r for r in noyes(1.0, 0.0396, 0.3, 25) if r[0] > 16 and r[0] < 21.9]
BENT = [(x * (1 - x) * (x + Q) / (x - Q), x) for x in (10 ** (-3.06 + 0.002 * i) for i in range(1530)) if x > Q * 1.0005]
TURN = min((p for p in BENT if p[1] < 0.05), key=lambda p: p[0])
SUMMIT = max((p for p in BENT if p[1] > 0.05), key=lambda p: p[0])
assert round(TURN[1], 4) == 0.0019 and round(SUMMIT[1], 2) == 0.50


@figure("p4-14-fast-jumps-slow-ways", size=(WIDE, 3.0), kind="graph",
        alt="A map with the signal z to the right and the helper x upwards on a scale of powers of ten. A dashed bent curve has the shape of a long S. "
            "The loop follows its upper and its lower branch, with the word slow, and leaves the curve at the two bends in nearly upright lines, with "
            "the word jump.")
def jumps(c):
    page(c, WIDE, 3.0)
    f = frame(c, (0, 0.35), (-3.5, 0.2), (1.7, 1.0, 9.8, 7.1))
    f.axes("\\text{signal } z", "\\text{helper } x", "", "", xticks=(0, 0.1, 0.2, 0.3), yticks=(-3, -2, -1, 0),
           yticklabels=["0.001", "0.01", "0.1", "1"], over=0.2)
    bent = [p for p in BENT if p[0] <= 0.35]
    c.path(f.pts([p[0] for p in bent], [math.log10(p[1]) for p in bent]), color=GREY, width=1.0, dash="dashed")
    trace(c, f, [r[2] for r in LOOP], [math.log10(r[1]) for r in LOOP], color=HIDDEN, width=1.8)
    c.text(f(0.17, -2.9), "slow: the signal fades", pos="center")
    c.text(f(0.17, 0.1), "slow: the signal rises", pos="center")
    c.text(f(0.305, -1.4), "jump down", pos="left", color=BACK)
    c.text(f(0.02, -2.0), "jump up", pos="right", color=BACK)
