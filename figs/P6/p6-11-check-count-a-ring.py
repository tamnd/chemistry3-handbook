"""P6, Chapter 11, fig:rdf-check-ring. A piece of another tray with one coloured ring (simulated)."""

from _p6_11 import BACK, ENERGY, FACTOR, FILL, GREY, MARK, NARROW, TRAYS, WAY, dist, page, rect, rings, tint, words

from chb.figlib import figure


@figure("p6-11-check-count-a-ring", size=(NARROW, 2.9), kind="drawing",
        alt="A piece of a tray with beads, each with a dot in its middle. A red bead is in the middle, and the ring from 12 "
            "to 14 millimetres around it is coloured. Four dots lie in the ring.")
def fig(c):
    page(c, NARROW, 2.9)
    p = TRAYS["walls-2"]
    i = min(range(200), key=lambda j: dist(p[j], (58.33, 65.03)))
    assert rings(p, i, 12, n=1) == [4]
    x, y = p[i]
    k = 0.15
    u, v = 4.2, 3.65
    c.circle((u, v), 14 * k, color=FACTOR, width=1.0, fill=tint(FACTOR, 0.62), layer=BACK)
    c.circle((u, v), 12 * k, color=FACTOR, width=1.0, fill="white", layer=BACK)
    for j, q in enumerate(p):
        a, b = u + k * (q[0] - x), v + k * (q[1] - y)
        if 0.95 < a < 7.4 and 0.75 < b < 6.55:
            c.circle((a, b), 3 * k, color=ENERGY if j == i else WAY, width=0.9, fill=tint(ENERGY, 0.4) if j == i else None, layer=FILL)
            c.circle((a, b), 0.045, color=None, fill="ink", layer=MARK)
    rect(c, 0.5, 0.3, 7.85, 7.0, color=GREY, width=1.0)
    c.segment((8.4, 1.0), (8.4 + 10 * k, 1.0), width=1.6)
    words(c, 8.4 + 5 * k, 1.4, "10 mm")
    words(c, 8.3, 5.2, "chance: 2.27", pos="right", color=FACTOR)
    words(c, 8.3, 4.6, "in this ring", pos="right", color=FACTOR)
