"""F4, Chapter 6, fig:dep-sucrose. Sucrose as two rings that share an oxygen atom."""

import numpy as np
from _f4_06 import FIVE, clear, group, haworth, page, sides

from chb.figlib import FULL, figure

PATH = "structures/sucrose.yaml"
# O1 C2 C3 O4 C5 C6 O7 O8 C9 O10 C11 C12 O13 C14 O15 C16 O17 C18 O19 C20 O21 C22 O23
GLUCOSE, FRUCTOSE = (10, 9, 18, 16, 14, 11), (4, 3, 22, 20, 5)
NAMES = {None: "H", 8: "x", 19: "OH", 17: "OH", 15: "OH", 12: "CH2OH", 2: "CH2OH", 23: "OH", 21: "OH", 6: "CH2OH"}


def words(ring):
    return {k: {w: NAMES[n] for w, n in two.items()} for k, two in enumerate(sides(PATH, ring)) if two}


@figure("f4-06-sucrose-read", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Sucrose, C12H22O11. At the left a ring of six, from glucose. At the right a ring of five, from fructose. An oxygen "
            "atom joins carbon 1 of the glucose ring to carbon 2 of the fructose ring, and it stands below both.")
def sucrose_read(c):
    page(c, FULL, 2.2, low=0.0)
    one, two = words(GLUCOSE), words(FRUCTOSE)
    assert one[1]["down"] == "x" and two[4]["down"] == "x", (one, two)
    del one[1]["down"], two[4]["down"]
    y, size = 3.4, 1.3
    p = haworth(c, (3.7, y), one, size=size, numbers={1: "1"})
    q = haworth(c, (9.3, y), two, size=size, shape=FIVE, numbers={4: "2"})
    a, b = p[1], q[4]
    m = np.array([(a[0] + b[0]) / 2, y - 1.25])
    box = group(c, m, "O")
    for s in (a, b):
        low = np.array([s[0], m[1]])
        c.path([s, low, m - clear(m, low, box) * np.sign(m - low) * (1, 0)], width=1.0)
    c.text((3.7, 0.4), "from glucose", color="mutedtext")
    c.text((9.6, 0.4), "from fructose", color="mutedtext")
