"""P5, Chapter 12, fig:ftr-opening. The raw signal of hydrogen chloride, whole and enlarged."""

from _p5_10 import FULL, GREY, INK, SHAKE, Graph, W, figure, page, say, says
from _p5_12 import light, np, pairs, signal, way

H, N = 3.4, 6800
RAW = signal(light())[:N]


def many(y):
    """The same line with fewer points: the lowest and the highest one of each eight."""
    out = []
    for k in range(0, len(y), 8):
        part = y[k:k + 8]
        i, j = sorted((int(part.argmin()), int(part.argmax())))
        out += [k + i, k + j]
    return np.array(out)


@figure("p5-12-opening-raw-signal", size=(FULL, H), kind="graph",
        alt="Two lines against the difference of the ways, from just before 0 to 4.3 millimetres. The upper one has one high spike at 0, near the left end, and is flat beside it. The lower one is the same line enlarged a thousand times: small packets of waves that come back about every half millimetre and slowly get lower.")
def draw(c):
    page(c, FULL, H)
    k = many(RAW)
    a = Graph(c, (0.5, 5.0, W - 0.3, 8.2), (-0.03, 0.43), (-0.55, 1.05))
    b = Graph(c, (0.5, 1.05, W - 0.3, 4.0), (-0.03, 0.43), (-0.8, 0.8))
    near = k[way(k) < 0.03]
    a.line([(-x, y) for x, y in pairs(way(near), RAW[near])][::-1] + pairs(way(k), RAW[k]), INK, 1.1)
    far = k[k > 300]
    b.line(pairs(way(far), np.clip(1000 * RAW[far], -0.8, 0.8)), SHAKE, 0.8)
    b.frame((), [(v / 10, str(v)) for v in range(5)], grid=False)
    b.names("difference of the two ways, mm")
    say(c, a.x(0.012), 7.7, "what the detector writes", pos="right")
    say(c, b.x(0.03), 4.2, "the same, a thousand times enlarged", pos="right", color=SHAKE)
    c.segment((a.r[0], a.y(0)), (a.r[2], a.y(0)), color=GREY, width=0.3)
    says(c, W - 0.3, 8.2, "calculated")
