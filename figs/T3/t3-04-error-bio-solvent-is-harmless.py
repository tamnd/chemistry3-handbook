"""T3, Chapter 4, fig:svt-wrong-bio. Ethanol from two sources is one substance with one label."""

import math

from _t3 import ENERGY, GONE, GREY, arrow, page, tint, words

from chb.figlib import figure


@figure("t3-04-error-bio-solvent-is-harmless", size=(5.3, 3.2), kind="drawing",
     alt="Two roads to one molecule. Above, a stalk with grain; below, a barrel. Both arrows lead to the same drawn ethanol molecule, and from it one arrow leads to a label with the words: catches fire easily.")
def bio(c):
    page(c, 5.3, 3.2)
    x, y = 1.7, 5.0
    c.path([(x, y), (x + 0.05, y + 1.0), (x + 0.2, y + 1.9)], color=GONE, width=1.8)
    for k in range(5):
        for s in (-1, 1):
            u, v = x + 0.08 + 0.028 * k + s * 0.17, y + 0.95 + 0.24 * k
            c.polygon([(u + 0.1 * math.cos(t) * 1.0 + s * 0.06 * math.sin(t), v + 0.17 * math.sin(t)) for t in [2 * math.pi * i / 20 for i in range(20)]], fill=tint(GONE, 0.5), color=GONE, width=0.7)
    words(c, x, 4.55, "from a field")
    y = 1.6
    c.polygon([(x - 0.6, y), (x + 0.6, y), (x + 0.6, y + 1.6), (x - 0.6, y + 1.6)], fill=tint(GREY, 0.6), color=GREY, width=1.2)
    for v in (0.5, 1.1):
        c.segment((x - 0.68, y + v), (x + 0.68, y + v), color=GREY, width=2.0)
    words(c, x, 1.15, "from oil or gas")
    arrow(c, [(3.0, 5.7), (4.6, 4.7)], "mass")
    arrow(c, [(3.0, 2.5), (4.6, 3.5)], "mass")

    def atom(u, v, r, ink, s, light):
        c.circle((u, v), r, fill=ink, color="ink", width=0.8)
        c.text((u, v), s, color="white" if not light else "ink", size="small")

    a, b, o, h = (5.7, 3.9), (6.75, 4.35), (7.75, 3.85), (8.4, 4.35)
    small = [(a, (5.05, 4.3)), (a, (5.25, 3.25)), (a, (6.1, 3.2)), (b, (6.45, 5.1)), (b, (7.15, 5.05))]
    for p, q in [(a, b), (b, o), (o, h)] + small:
        c.segment(p, q, color="ink", width=2.0)
    for p in [q for _, q in small] + [h]:
        atom(*p, 0.21, "white", "H", True)
    atom(*a, 0.34, "#43474D", "C", False)
    atom(*b, 0.34, "#43474D", "C", False)
    atom(*o, 0.34, "#C30503", "O", False)
    words(c, 6.75, 2.45, "one molecule, ethanol")
    arrow(c, [(8.9, 4.0), (9.9, 4.0)], "mass")
    c.rounded_rect(10.1, 3.05, 13.1, 4.95, 0.12, color=ENERGY, width=1.4, fill="white")
    words(c, 11.6, 4.0, ["catches fire", "easily"], colour=ENERGY)
    words(c, 11.6, 2.45, "one label")
