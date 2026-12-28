"""Q2, Chapter 9, fig:spr-three-views. Cold liquid argon in glass, balls that move, and the energy of a pair."""

from _q2_09 import (BACK, FIELD, FILL, FULL, GREY, HYBRID, MARK, SMALL, arrow, ball, cos, dist, graph, hypot, page, pair, pi, random,
                    sin, through, tint, words)

from chb.figlib import figure


@figure("q2-09-three-views-liquid-argon", size=(FULL, 2.6), kind="three-views",
        alt="Three panels. Left: a glass vessel with double walls that is half full of a clear liquid. Middle: a round window with "
            "orange balls close together, each with a short arrow in its own direction. Right: the energy of two balls against their "
            "distance, steep at the left, lowest at 0.39 nanometre and near zero at 0.8.")
def fig(c):
    page(c, FULL, 2.6)
    words(c, 2.0, 6.2, "What you see")
    words(c, 6.6, 6.2, "What the balls do")
    words(c, 11.2, 6.2, "What the rule says")
    c.path([(0.9, 5.2), (0.9, 1.9), (1.2, 1.5), (2.8, 1.5), (3.1, 1.9), (3.1, 5.2)], width=1.4)
    c.path([(1.15, 5.2), (1.15, 2.05), (1.35, 1.78), (2.65, 1.78), (2.85, 2.05), (2.85, 5.2)], width=1.0)
    c.segment((0.9, 5.2), (1.15, 5.2), width=1.2)
    c.segment((2.85, 5.2), (3.1, 5.2), width=1.2)
    c.path([(1.17, 3.7), (1.17, 2.07), (1.37, 1.8), (2.63, 1.8), (2.83, 2.07), (2.83, 3.7)], closed=True, color=None, fill=tint(HYBRID, 0.82), layer=BACK)
    c.segment((1.17, 3.7), (2.83, 3.7), color=HYBRID, width=1.1)
    words(c, 2.0, 0.6, "liquid argon at 85 K", size=SMALL)
    c.circle((6.6, 3.4), 2.15, color=GREY, width=1.0, fill=tint(FIELD, 0.96), layer=BACK)
    rnd, at = random.Random(4), []
    for _ in range(20000):
        q = (rnd.uniform(4.7, 8.5), rnd.uniform(1.5, 5.3))
        if hypot(q[0] - 6.6, q[1] - 3.4) < 1.78 and all(dist(q, o) > 0.72 for o in at):
            at.append(q)
    for x, y in at:
        t, s = rnd.uniform(0, 2 * pi), rnd.uniform(0.38, 0.58)
        ball(c, x, y, r=0.31, k=0.6, layer=FILL)
        arrow(c, (x, y), (x + s * cos(t), y + s * sin(t)), width=0.9, layer=MARK)
    words(c, 6.6, 0.6, "drawn, one moment", size=SMALL)
    f = graph(c, (9.8, 1.6, 13.0, 5.1), (0.3, 0.8), (-1.2, 1.2), (0.4, 0.6, 0.8), (-1, 0, 1), "distance / nm", "energy / (kJ/mol)", xat=-1.2)
    c.segment(f(0.3, 0), f(0.8, 0), color=GREY, width=0.6)
    through(c, f, [(0.3 + 0.002 * i, pair(0.3 + 0.002 * i)) for i in range(251)], width=1.8)
