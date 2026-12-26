"""P6, Chapter 11, fig:rdf-move-ring. A ring of 2 mm around a bead, and the ratio of 88 beads with this ring marked (simulated)."""

from _p6_11 import FACTOR, FILL, FULL, RED, TRAY, graph, inner, one, page, ratios, steps, tray, words

from chb.figlib import figure


@figure("p6-11-move-the-ring", size=(FULL, 3.0), kind="drawing",
        alt="Left: a part of a tray with beads and a green ring from 6 to 8 millimetres around a red bead; the middle of one "
            "bead lies in it. An arrow points outwards. Right: columns of the ratio against the distance for 88 beads: "
            "nothing up to 6 millimetres, then 1.49, which is green, 1.23, 0.75 and four columns near one.")
def fig(c):
    page(c, FULL, 3.0)
    k = 0.125
    x, y = TRAY[RED]
    box = (x - 22, y - 22, x + 22, y + 22)
    tray(c, 0.5, 1.2, k, TRAY, box, red=(RED,), dots=True)
    u, v = 0.5 + 22 * k, 1.2 + 22 * k
    c.circle((u, v), 7 * k, color=FACTOR, width=2 * k * 72 / 2.54 * 0.45, layer=FILL)
    c.circle((u, v), 6 * k, color=FACTOR, width=1.0)
    c.circle((u, v), 8 * k, color=FACTOR, width=1.0)
    c.arrow((u + 8 * k, v), (u + 15 * k, v), color=FACTOR, width=1.8)
    words(c, u, 0.7, "a ring from 6 to 8 mm")
    f = graph(c, (7.5, 1.4, 12.9, 6.6), (0, 20), (0, 1.8), (0, 6, 12, 18), (0, 1), "distance / mm", "ratio")
    some = inner(TRAY)
    assert len(some) == 88
    g = ratios(TRAY, some, low=0, width=2, n=10)
    print([round(q, 2) for q in g])
    steps(c, f, g, 0, 2)
    steps(c, f, g[3:4], 6, 2, color=FACTOR, k=0.15)
    one(c, f, "")
    words(c, 10.9, 6.2, "88 beads are asked")
