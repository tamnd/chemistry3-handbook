"""S2, Chapter 1, fig:pud-four-wet-things. Hair, a floor, a leaf and a towel, first wet and then dry."""

from _s2 import cards, drop, page, person, pool, rim
from _s2_01 import cloths, leaf

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-four-wet-things", size=(FULL, 3.5), kind="drawing",
        alt="Two rows of four cards. The top row is wet: Mai with drops on her hair, a floor with a puddle, a leaf with drops, a yellow towel with drops. "
            "The row under it shows the same four things without water.")
def four_wet_things(c):
    page(c, FULL, 3.5)
    places = cards(c, 3.5, "ABCDABCD")
    for k, a in enumerate(places):
        wet = k < 4
        if k % 4 == 0:
            s = 0.5 * a.s
            p = person(c, "mai", (a.at[0], a.at[1] - 1.45 * s), s, left=None, right=None, legs=False, mood="smile")
            if wet:
                for x, y in ((-0.75, 5.75), (-0.2, 6.0), (0.45, 5.9), (0.95, 5.3), (-1.12, 4.7), (1.1, 4.4)):
                    drop(p, (x, y), 0.2)
                drop(p, (-1.3, 3.9), 0.18)
                drop(p, (1.35, 3.6), 0.18)
        elif k % 4 == 1:
            g = a.sub((0, 1.0))
            for i in range(3):
                for j in range(3):
                    u, v = -1.2 + 0.8 * i, -0.8 + 0.53 * j
                    g.shape([(u, v), (u + 0.78, v), (u + 0.78, v + 0.51), (u, v + 0.51)], "#F4E6CF" if (i + j) % 2 else "#E2CDA9", "#B79C74", 1.0)
            if wet:
                pool(g, rim(0.95))
        elif k % 4 == 2:
            leaf(a, wet)
        else:
            cloths(a.sub((0, 0.05)), "open", wet)
