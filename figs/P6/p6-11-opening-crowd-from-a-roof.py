"""P6, Chapter 11, fig:rdf-opening. 150 people on a square from above (simulated)."""

from _p6_11 import BACK, ENERGY, FILL, FULL, GREY, MARK, STORE, WAY, cos, crowd, dist, page, pi, random, rect, sin, tint, words

from chb.figlib import figure


@figure("p6-11-opening-crowd-from-a-roof", size=(FULL, 3.3), kind="drawing",
        alt="A square seen from above with 150 people, each as a head with shoulders, at random places. None is nearer than "
            "half a metre to another. The person near the middle is red, and a dashed circle with the radius of half a metre "
            "around him is empty. A bar shows two metres.")
def fig(c):
    page(c, FULL, 3.3)
    k = 1.03
    p = crowd()
    red = min(range(150), key=lambda i: dist(p[i], (5, 3.75)))
    near = [dist(p[red], q) for i, q in enumerate(p) if i != red]
    assert (sum(v < 0.5 for v in near), sum(v < 1 for v in near)) == (0, 4)
    rect(c, 1.5, 0.35, 1.5 + 10 * k, 0.35 + 7.5 * k, color=GREY, width=1.0, fill=STORE, k=0.95, layer=BACK)
    rnd = random.Random(2)
    for i, (x, y) in enumerate(p):
        u, v, a, color = 1.5 + k * x, 0.35 + k * y, rnd.uniform(0, 2 * pi), ENERGY if i == red else WAY
        s = [(u + 0.2 * cos(a) * cos(t * pi / 12) - 0.09 * sin(a) * sin(t * pi / 12), v + 0.2 * sin(a) * cos(t * pi / 12) + 0.09 * cos(a) * sin(t * pi / 12)) for t in range(24)]
        c.path(s, closed=True, color=color, width=0.6, fill=tint(color, 0.7), layer=FILL)
        c.circle((u, v), 0.085, color=color, width=0.6, fill=color if i == red else tint(color, 0.35), layer=MARK)
    c.circle((1.5 + k * p[red][0], 0.35 + k * p[red][1]), 0.5 * k, color=ENERGY, width=1.0, dash="dashed")
    c.segment((12.05, 0.6), (12.05, 0.6 + 2 * k), width=1.6)
    words(c, 12.2, 0.6 + k, "2 m", pos="right")
