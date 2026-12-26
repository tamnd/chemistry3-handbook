"""P6, Chapter 11, fig:rdf-three-views. A cup of water, its molecules at one moment, and the measured curve."""

from _p6_11 import (BACK, ENERGY, FACTOR, FILL, FULL, GREY, MARK, SMALL, STORE, WARM, WATER, WAY, cos, dist, graph, hypot, one,
                    page, pi, random, scatter, sin, through, tint, top, words)

from chb.figlib import figure


@figure("p6-11-three-views-liquid", size=(FULL, 2.6), kind="three-views",
        alt="Three panels. Left: a cup that is half full of water. Middle: a round window with bent water molecules at all "
            "angles, each with one oxygen and two small hydrogen atoms; one molecule has four near neighbours. Right: a curve "
            "that begins near zero at 0.24 nanometre, has a peak of 2.6 at 0.28, a flat valley, a low hill at 0.45, and is "
            "one farther out.")
def fig(c):
    page(c, FULL, 2.6)
    words(c, 2.0, 6.2, "What you see")
    words(c, 6.6, 6.2, "What the molecules do")
    words(c, 11.2, 6.2, "What one counts")
    c.path([(0.9, 4.9), (1.15, 1.5), (2.85, 1.5), (3.1, 4.9)], width=1.6)
    c.path([(0.99, 3.7), (1.15, 1.55), (2.85, 1.55), (3.01, 3.7)], closed=True, color=None, fill=tint(WAY, 0.8), layer=BACK)
    c.segment((0.99, 3.7), (3.01, 3.7), color=WAY, width=1.2)
    words(c, 2.0, 0.6, "a cup of water", size=SMALL)
    c.circle((6.6, 3.4), 2.15, color=GREY, width=1.0, fill=tint(STORE, 0.95), layer=BACK)
    rnd = random.Random(8)
    mid = [(6.6, 3.4), (6.02, 4.02), (7.25, 3.95), (6.15, 2.68), (7.2, 2.82)]
    rest = [q for q in scatter(5, (4.7, 1.5, 8.5, 5.3), 0.68) if hypot(q[0] - 6.6, q[1] - 3.4) < 1.78 and all(dist(q, m) > 0.68 for m in mid)]
    for i, (x, y) in enumerate(mid + rest):
        a, color = rnd.uniform(0, 2 * pi), ENERGY if i == 0 else WAY
        for s in (-0.91, 0.91):
            c.circle((x + 0.23 * cos(a + s), y + 0.23 * sin(a + s)), 0.12, color=GREY, width=0.6, fill="white", layer=FILL)
        c.circle((x, y), 0.21, color=color, width=0.7, fill=tint(color, 0.35), layer=MARK)
    words(c, 6.6, 0.6, "one moment, drawn", size=SMALL)
    f = graph(c, (9.75, 1.6, 13.0, 5.1), (0.2, 0.8), (0, 3), (0.2, 0.4, 0.6, 0.8), (0, 1, 2, 3), "distance / nm", "$g(r)$")
    one(c, f, "")
    g = WATER[WARM]
    assert [round(v, 2) for v in top(g, 0.2, 0.35)] == [0.28, 2.58] and round(top(g, 0.4, 0.5)[0], 3) == 0.454
    through(c, f, g, color=FACTOR, width=1.8, least=top(g, 0.23, 0.26, True)[0])
