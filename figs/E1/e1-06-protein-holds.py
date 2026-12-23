"""E1, Chapter 6, fig:pan-holds. An open chain of a protein on the skin of a steel, with the places where they hold on."""

from _e1 import page
from _e1_06 import CHROME, HOLD, MARK, OILY, STEEL, atom, chain, oxide, quad, tint

from chb.figlib import FILL, FULL, figure


@figure("e1-06-protein-holds", size=(0.95 * FULL, 2.2), kind="particles",
        alt="Below lies grey steel, on it an oxide of red oxygen ions and purple metal ions. A long teal chain lies along the oxide. At eleven of its blue "
            "dots a dashed line leads down to an ion of the oxide, red or purple. In one place the chain has let go and makes an arch away from the oxide.")
def holds(c):
    page(c, 0.95 * FULL, 2.2)
    quad(c, 0.2, 0.3, 9.4, 1.0, color=None, fill=tint(STEEL, 0.55), layer=FILL)
    metal = []
    top = oxide(c, 0.2, 9.4, 1.0, 3, 0.17, 0.85, 4, metal=metal)
    ends = [(q, 0.12) for q in top] + [(q, 0.10) for q in metal]
    knots = [(0.3, 2.75), (0.9, 2.35), (1.6, 2.5), (2.2, 2.3), (2.9, 2.55), (3.5, 2.3), (4.1, 2.9), (4.6, 3.8), (5.2, 4.2), (5.8, 3.7), (6.2, 2.85), (6.7, 2.3), (7.3, 2.5), (7.9, 2.3),
             (8.5, 2.5), (9.2, 2.35)]
    pts = []
    for i in range(1, len(knots) - 2):
        a, b, d, e = knots[i - 1:i + 3]
        for k in range(10):
            t = k / 10
            pts.append(tuple(0.5 * (2 * b[j] + (d[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * d[j] - e[j]) * t * t + (3 * b[j] - a[j] - 3 * d[j] + e[j]) * t**3) for j in (0, 1)))
    places = [(p, "oily" if i % 3 == 2 else "hold") for i, p in enumerate(pts[2::6])]
    chain(c, pts, places, 0.085, 1.9)
    for p, sort in places:
        if sort == "hold" and p[1] < 2.75:
            q, up = min(ends, key=lambda s: (s[0][0] - p[0]) ** 2 + (s[0][1] - p[1]) ** 2)
            c.segment(p, (q[0], q[1] + up), color=HOLD, width=1.1, dash="densely dashed", layer=MARK)
    c.text((7.5, 4.5), "one place has let go,", pos="center")
    c.text((7.75, 4.05), "the others still hold", pos="center")
    c.text((2.3, 3.4), "an open chain of a protein", pos="center")
    c.text((9.65, 1.45), "the skin", pos="right")
    c.text((9.65, 0.65), "the steel", pos="right")
    for y, colour, words in ((3.4, HOLD, "charged end"), (2.95, OILY, "like oil"), (2.5, CHROME, "metal ion"), (2.05, "#C81E1E", "oxygen ion")):
        if colour in (HOLD, OILY):
            c.circle((9.85, y), 0.085, fill=colour, color=colour, width=0.3)
        else:
            atom(c, (9.85, y), 0.13, colour)
        c.text((10.05, y), words, pos="right")
