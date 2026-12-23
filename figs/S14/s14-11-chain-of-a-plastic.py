"""S14, Chapter 11, fig:gia-chain-of-a-plastic. Pieces of three chains of polyethylene."""

import math

from _s14_11 import CARBON, LINE, LONE, MARK, STRUT, page

from chb.figlib import FULL, figure

COLOURS = "real"


def chain(c, y0, x0, x1, bend):
    """A zigzag of carbon atoms along a gentle curve, each with two hydrogen atoms. The ends fade out as dotted lines."""
    n = round((x1 - x0) / 0.42)
    mid = [(x0 + (x1 - x0) * k / n, y0 + bend * math.sin(math.pi * k / n)) for k in range(n + 1)]
    p = [(x, y + (0.14 if k % 2 else -0.14)) for k, (x, y) in enumerate(mid)]
    for k, (x, y) in enumerate(p):
        s = 1 if k % 2 else -1
        for d in (-0.13, 0.13):
            c.segment((x, y), (x + d, y + 0.3 * s), color=LINE, width=1.0)
            c.circle((x + d, y + 0.3 * s), 0.075, n=36, fill="white", color="ink", width=0.7)
    for a, b in zip(p, p[1:], strict=False):
        c.segment(a, b, color=CARBON, width=2.6)
    for a, s in ((p[0], -1), (p[-1], 1)):
        for k in range(3):
            c.circle((a[0] + s * (0.28 + 0.2 * k), a[1]), 0.035, fill="ink", color=None)
    for q in p:
        c.circle(q, 0.13, n=36, fill=CARBON, color="white", width=0.5)


@figure("s14-11-chain-of-a-plastic", size=(FULL, 2.15), kind="structure",
        alt="Three long zigzag chains of dark carbon atoms, one over the other, each carbon atom with two small white hydrogen atoms. Dots at both ends show that the chains go on. "
            "No line joins one chain to the next. A mark along a chain says strong, and a mark between two chains says weak.")
def chain_of_a_plastic(c):
    page(c, FULL, 2.15)
    for y, bend in ((4.3, -0.25), (2.75, 0.2), (1.2, -0.15)):
        chain(c, y, 0.9, 9.6, bend)
    c.path([(10.7, 4.35), (12.9, 4.35)], color=MARK, width=1.6, arrow="<->")
    c.text((11.8, 4.75), STRUT + "strong", color=MARK)
    c.text((11.8, 3.95), STRUT + "along a chain", color=MARK, size="footnotesize")
    c.path([(10.9, 1.35), (10.9, 2.75)], color=LONE, width=1.6, arrow="<->")
    c.text((11.1, 2.25), STRUT + "weak", pos="right", color=LONE)
    c.text((11.1, 1.8), STRUT + "chain to chain", pos="right", color=LONE, size="footnotesize")
