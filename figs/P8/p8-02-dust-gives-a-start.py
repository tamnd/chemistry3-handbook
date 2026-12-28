import math

from _p8 import ATTRACT, EDGE, GRAIN, GREY, REPEL, STRUT, WATER, ball, dot, page, tint

from chb.figlib import FILL, FULL, MARK, figure

COLOURS = "real"


@figure("p8-02-dust-gives-a-start", size=(FULL, 3.0), kind="drawing",
        alt="Two pictures. Left, a few molecules make a heap, and below a ball stands on the climbing side of a hill, before its top. "
            "Right, a grey grain with a layer of water, and below a ball stands behind the top of the same hill, where the way goes "
            "down.")
def dust(c):
    page(c, FULL, 3.0)
    for x, words in ((3.4, "clean air"), (10.0, "a grain of dust")):
        c.text((x, 7.2), STRUT + words)
        g = lambda u: 7.0 * (u * u - u ** 3 / 1.5) * 0.85  # noqa: E731
        run = [1.52 * k / 80 for k in range(81)]
        put = lambda u, x=x, g=g: (x - 2.4 + 2.9 * u, 1.35 + 0.85 * g(u))  # noqa: E731
        c.path([put(u) for u in run], color=GREY, width=2.2)
        u = 0.45 if x < 5 else 1.3
        p = put(u)
        slope = math.atan2(put(u + 0.01)[1] - p[1], put(u + 0.01)[0] - p[0])
        m = (p[0] - 0.2 * math.sin(slope), p[1] + 0.2 * math.cos(slope))
        c.circle(m, 0.18, color=EDGE, width=1.0, fill=tint(WATER, 0.4), layer=MARK)
        k = -1 if x < 5 else 1
        n = (m[0] - 0.42 * math.sin(slope), m[1] + 0.42 * math.cos(slope))
        c.arrow(n, (n[0] + 0.8 * k * math.cos(slope), n[1] + 0.8 * k * math.sin(slope)), color=REPEL if k < 0 else ATTRACT, width=1.8, layer=MARK)
        c.text((x, 0.7), STRUT + ("most heaps roll back" if k < 0 else "behind the top, it only grows"), color=REPEL if k < 0 else ATTRACT)
    for a, b in ((0, 0), (0.42, 0.05), (0.2, 0.38), (-0.22, 0.36), (-0.4, -0.02), (-0.2, -0.36), (0.22, -0.36)):
        ball(c, 3.4 + a, 5.7 + b, 0.2, WATER, 0.6, edge=EDGE)
    for a, b in ((-1.7, 0.6), (1.6, 0.4), (1.3, -0.7), (-1.4, -0.6), (0.7, 0.85)):
        ball(c, 3.4 + a, 5.7 + b, 0.2, WATER, 0.6, edge=EDGE)
    grain = [(10.0 + (0.72 + 0.09 * math.sin(3 * t) + 0.05 * math.cos(5 * t)) * math.cos(t), 5.7 + (0.72 + 0.09 * math.sin(3 * t) + 0.05 * math.cos(5 * t)) * math.sin(t))
             for t in [2 * math.pi * k / 90 for k in range(90)]]
    c.circle((10.0, 5.7), 1.05, color=EDGE, width=1.4, fill=tint(WATER, 0.6), layer=FILL)
    c.path(grain, closed=True, color=GREY, width=1.0, fill=tint(GRAIN, 0.4), layer=FILL + 1)
    c.text((10.0, 5.7), "grain")
    c.segment((10.93, 6.0), (11.7, 6.4), color="muted", width=0.5)
    c.text((11.7, 6.4), STRUT + "water", pos="right", gap=2)
    dot(c, (10.93, 6.0), EDGE, 0.03)
