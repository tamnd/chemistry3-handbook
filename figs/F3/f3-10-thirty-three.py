"""F3, Chapter 10, fig:odd-thirty-three. Three titres at the limit of the test of Grubbs, to scale."""

import math

from _f3_10 import FAR, READ, farthest, limit

from chb.figlib import FULL, figure

PAIR, SEEN = (24.12, 24.14), 24.31


@figure("f3-10-thirty-three", size=(FULL, 1.45), kind="graph",
        alt="A line of titres from 24.1 to 24.8 millilitres. Two readings stand close together at 24.12 and 24.14. A reading at 24.31, an open "
            "ring, is not marked by the test. Only at 24.79, 0.66 millilitres from the middle of the pair, does the test begin to mark it.")
def thirty_three(c):
    lim = limit(3)
    ratio = math.sqrt((lim * lim / 4) / (4 / 9 - lim * lim / 3))
    assert 33 < ratio < 33.2
    edge = 24.13 + 0.02 * ratio
    assert abs(farthest([*PAIR, edge]) - lim) < 1e-6 and round(edge, 2) == 24.79 and farthest([*PAIR, SEEN]) < lim

    def x(v):
        return 17.6 * (v - 24.1)
    c.segment((x(24.1), 0), (x(24.81), 0), width=0.6)
    for k in range(8):
        c.tick((x(24.1 + 0.1 * k), 0))
        c.label((x(24.1 + 0.1 * k), 0), f"{24.1 + 0.1 * k:.1f}", pos="below", size="footnotesize", tick=True)
    for v in PAIR:
        c.point((x(v), 0.13), color=READ, r=2.8)
    c.circle((x(SEEN), 0.13), 0.1, color=FAR, width=0.9)
    c.point((x(edge), 0.13), color=FAR, r=2.8)
    c.text((x(24.13), 0.6), "gap 0.02", pos="center", color=READ, gap=0)
    c.text((x(SEEN), 0.6), "not marked", pos="center", color=FAR, gap=0)
    c.text((x(edge) + 0.2, 0.6), "marked from here on", pos="left", color=FAR, gap=0)
    c.arrow((x(24.13), 1.15), (x(edge), 1.15), color="muted", width=0.7, both=True)
    c.text((x(24.46), 1.15), "33 gaps, 0.66 mL", pos="above", gap=3)
    c.text((x(24.45), -0.95), "titre in mL", pos="center", gap=0)
