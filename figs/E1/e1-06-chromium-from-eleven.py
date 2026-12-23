"""E1, Chapter 6, fig:pan-eleven. Chromium at random places in iron: lonely at 5 percent of the mass, joined at 18.

The two pictures are flat, with 6 neighbours for each atom, and simulated. The curve is that of iron as it is, with 8.
"""

import math
import random

from _e1 import page
from _e1_06 import CHROME, IRON, atom

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph


def share(x):
    """The part of the atoms that is chromium, from the part of the mass."""
    return (x / 52.00) / (x / 52.00 + (1 - x) / 55.85)


def field(c, x0, y0, x, seed, cols=13, rows=13, r=0.142):
    rng, chrome = random.Random(seed), {}
    n = round(share(x) * cols * rows)
    places = [(i, j) for j in range(rows) for i in range(cols)]
    picked = set(rng.sample(places, n))
    for i, j in places:
        p = (x0 + r + 2 * r * (i + 0.5 * (j % 2)), y0 + r + 1.732 * r * j)
        if (i, j) in picked:
            chrome[(i, j)] = p
        atom(c, p, r, CHROME if (i, j) in picked else IRON)
    spots = list(chrome.values())
    for a in range(len(spots)):
        for b in range(a):
            if math.dist(spots[a], spots[b]) < 2.1 * r:
                c.segment(spots[a], spots[b], color=CHROME, width=3.4, layer=MARK)


@figure("e1-06-chromium-from-eleven", size=(FULL, 2.25), kind="graph",
        alt="Left a flat field of grey iron atoms with nine purple chromium atoms, of which only two touch. Middle the same field with 32 "
            "chromium atoms, and bars join 23 of them to groups. Right a graph: the mean number of chromium neighbours goes up from 0 to "
            "1.7 when the chromium rises from 0 to 20 percent of the mass, and it crosses 1 at 11.7 percent.")
def eleven(c):
    page(c, FULL, 2.25)
    field(c, 0.0, 1.15, 0.05, 1)
    field(c, 4.15, 1.15, 0.18, 0)
    c.text((1.9, 4.75), "5 percent chromium", pos="center")
    c.text((6.05, 4.75), "18 percent chromium", pos="center")
    c.text((1.9, 0.75), "most are lonely", pos="center")
    c.text((6.05, 0.75), "most are joined", pos="center")
    f = ph.Frame(c, (0, 20), (0, 2), box=(9.3, 1.15, 13.2, 4.95))
    f.axes("", "", "", "", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.5, 1, 1.5, 2])
    f.curve(lambda x: 8 * share(x / 100), 0, 20, color=CHROME)
    c.segment(f(0, 1), f(11.74, 1), color="mutedtext", width=0.7, dash="dashed")
    c.segment(f(11.74, 0), f(11.74, 1), color="mutedtext", width=0.7, dash="dashed")
    c.text((9.0, 5.5), "chromium neighbours", pos="right", gap=0)
    c.text((11.25, 0.25), "percent of the mass", pos="center")
    c.circle(f(11.74, 1), 0.07, fill=CHROME, color=CHROME)
    c.text(f(11.3, 1.16), "11.7", pos="left")
