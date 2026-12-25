"""P5, Chapter 12, fig:ftr-twenty. Twenty colours and their sum."""

import math

from _p5_10 import FULL, GREY, INK, Graph, W, figure, page, say, says, tint

H = 3.5
COLOURS = [800 + 3200 * k / 19 for k in range(20)]


@figure("p5-12-everything-meets-in-the-middle", size=(FULL, H), kind="graph",
        alt="Twenty thin waves, one above the other, from slow at the bottom to fast at the top. At the place zero all of them are at their top, elsewhere they are not in step. Below them stands their sum: one high spike at zero and small waves on both sides.")
def draw(c):
    page(c, FULL, H)
    v = [-12 + t / 20 for t in range(481)]
    total = [0.0] * len(v)
    for k, nu in enumerate(COLOURS):
        w = [math.cos(2 * math.pi * nu * t * 1e-4) for t in v]
        total = [p + q for p, q in zip(total, w, strict=True)]
        y = 3.75 + 0.235 * k
        c.path([(0.4 + (t + 12) / 24 * (W - 0.8), y + 0.105 * q) for t, q in zip(v, w, strict=True)], color=tint(INK, 0.35), width=0.7)
    g = Graph(c, (0.4, 1.0, W - 0.4, 3.3), (-12, 12), (-6, 20.5))
    assert abs(max(total) - 20) < 1e-9
    g.line(list(zip(v, total, strict=True)), "#C2410C", 1.8)
    c.segment((g.x(0), 1.0), (g.x(0), 8.45), color=GREY, width=0.9, dash="dashed")
    g.frame((), [(t, str(t).replace("-", "−")) for t in (-10, -5, 0, 5, 10)], grid=False)
    g.names("difference of the two ways, µm")
    say(c, g.x(0) + 0.35, 2.9, "all agree here", pos="right", color="#C2410C")
    say(c, 0.5, 2.6, "the sum", pos="right", color="#C2410C")
    says(c, 3.6, 0.22, "calculated")
