"""P3, Chapter 12, fig:ext-drying-over-a-salt. A closed box that holds its humidity."""

import random

from _p3_12 import GIBBS, LEFT, page, tex, tint, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

COLOURS = "real"
BLUE, PALE = "#2563EB", "#BFD3EE"
assert round(0.0103 / 0.0313, 2) == 0.33


@figure("p3-12-drying-over-a-salt", size=(FULL, 2.7), kind="drawing",
        alt="A closed box with two heaps on its floor, a dark blue one with five waters and a pale one with three. Water molecules "
            "are in the air above. One arrow goes from the blue heap to the air and one from the air to the pale heap. A gauge shows 33 percent humidity.")
def drying(c):
    page(c, FULL, 2.7)
    c.rounded_rect(0.4, 0.6, 7.6, 6.4, 0.1, color="ink", width=1.4, fill="#F8FAFC")
    rnd = random.Random(12)
    for x0, colour, words_ in ((2.2, BLUE, "CuSO4*5H2O"), (5.8, PALE, "CuSO4*3H2O")):
        for row, n in enumerate((7, 6, 4, 2)):
            for k in range(n):
                x, y = x0 + 0.4 * (k - (n - 1) / 2) + rnd.uniform(-0.05, 0.05), 0.85 + 0.33 * row
                s = 0.2
                c.path([(x - s, y - 0.12), (x + 0.04, y - 0.2), (x + s, y - 0.03), (x + 0.1, y + 0.18), (x - s + 0.04, y + 0.14)], closed=True,
                       color="#1E3A8A", width=0.5, fill=colour)
    for x, y in ((1.2, 5.6), (3.9, 5.7), (6.7, 5.5), (2.9, 4.5), (5.1, 4.4), (3.9, 3.2)):
        pt.molecule(c, (x, y), "H2O", r=0.2, turn=rnd.uniform(0, 360), show="none")
    c.arrow((2.2, 2.35), (2.2, 4.0), color=GIBBS, width=1.8)
    c.arrow((5.8, 4.0), (5.8, 2.35), color=GIBBS, width=1.8)
    words(c, (2.05, 3.2), "gives", pos="left", color=GIBBS)
    words(c, (5.95, 3.2), "takes", pos="right", color=GIBBS)
    words(c, (8.1, 5.75), "vapour: 0.0103 bar", pos="right", gap=0)
    words(c, (8.1, 5.25), "of 0.0313 bar over water", pos="right", gap=0)
    c.rounded_rect(8.1, 3.75, 9.9, 4.65, 0.12, color=GIBBS, width=1.2, fill=tint(GIBBS, 0.85))
    c.text((9.0, 4.2), "33 \\%", size="Large", color=GIBBS)
    words(c, (10.1, 4.2), "humidity", pos="right", gap=0)
    words(c, (8.1, 2.6), "dark: five waters", pos="right", color=BLUE, gap=0)
    words(c, (8.1, 2.1), "pale: three waters", pos="right", color=LEFT, gap=0)
    words(c, (8.1, 1.3), "It holds while both are there.", pos="right", color="mutedtext", gap=0)
