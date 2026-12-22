"""F3, Chapter 10, fig:odd-lab-goes-blind. The farthest coin among twenty in units of s, for one to five heavy coins."""

import math

from _f3_10 import FAR, READ, limit, near

from chb.figlib import WIDE, figure


@figure("f3-10-lab-goes-blind", size=(WIDE, 2.2), kind="graph", aspect="auto",
        alt="Points for 1 to 5 heavy coins among twenty. The distance of a heavy coin from the mean, in units of s, falls from 4.25 over 2.92, 2.32 "
            "and 1.95 to 1.69. A dashed line stands at the limit 2.71. Only the first two points lie above it.")
def goes_blind(c):
    # Two sorts of coins without any scatter: k heavy ones among N have the distance (N-k)d/N and the sum of squares k(N-k)d^2/N.
    n = 20
    g = [math.sqrt((n - 1) * (n - k) / (n * k)) for k in range(1, 6)]
    assert all(near(a, b, 2) for a, b in zip(g, (4.25, 2.92, 2.32, 1.95, 1.69), strict=True))
    cut = limit(n)
    c.segment((0.5, 0), (5.6, 0), width=0.6)
    c.segment((0.5, 0), (0.5, 4.7), width=0.6)
    for v in range(5):
        c.tick((0.5, v), direction=(1, 0))
        c.label((0.5, v), str(v), pos="left", size="footnotesize", tick=True)
    c.segment((0.5, cut), (5.6, cut), color="muted", width=0.8, dash="dashed")
    c.text((5.6, cut), "limit 2.71", pos="above left", color="muted", gap=3)
    for k, v in enumerate(g, 1):
        c.tick((k, 0))
        c.label((k, 0), str(k), pos="below", size="footnotesize", tick=True)
        c.segment((k, 0), (k, v), color=FAR if v > cut else READ, width=1.0)
        c.point((k, v), color=FAR if v > cut else READ, r=3.2)
    c.text((1.1, 4.3), "found", pos="right", color=FAR, gap=5)
    c.text((3.1, 2.25), "not found", pos="right", color=READ, gap=5)
    c.math((0.5, 5.0), "G", pos="center", gap=0) if hasattr(c, "math") else c.label((0.5, 5.0), "G", pos="center", gap=0)
    c.text((3.0, -1.05), "heavy coins among twenty", pos="center", gap=0)
