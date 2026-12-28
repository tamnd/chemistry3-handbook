"""P8, Chapter 10, fig:stl-scale. Small things on one scale with steps of ten."""

import math

from _p8_10 import BACK, BLUE, GRAIN, OIL, VIOLET, WATER, arrow, grain, page, says, tint, words

from chb.figlib import figure


@figure("p8-10-scale-of-small", size=(5.3, 2.9), kind="graph", aspect="auto",
     alt="A line from 0.1 nm to 1 mm with steps of ten. A grey band from 1 nm to 1 µm has the word colloid. Above and below the line stand a molecule of water, a molecule of sugar, a virus, a ball of casein, a drop of fat, starch, fine sand and the waves of light that we see.")
def scale_of_small(c):
    page(c, 5.3, 2.9)
    def at(d):
        return 1.0 + (math.log10(d) + 10) / 7 * 11.4
    c.polygon([(at(1e-9), 0.6), (at(1e-6), 0.6), (at(1e-6), 6.2), (at(1e-9), 6.2)], fill=tint(GRAIN, 0.84), color=None, width=0, layer=BACK)
    words(c, at(3.16e-8), 6.6, "colloid", colour="ink")
    c.path([(0.7, 3.6), (12.9, 3.6)], color="ink", width=1.2, arrow="->")
    for k, n in enumerate(("0.1 nm", "1 nm", "10 nm", "100 nm", "1 µm", "10 µm", "100 µm", "1 mm")):
        x = at(10 ** (k - 10))
        c.segment((x, 3.5), (x, 3.7), width=1.0)
        words(c, x, 3.18, n, size="small")
    for d, y, r, n, col in ((3e-10, 4.3, 0.06, ["molecule", "of water"], WATER), (1e-9, 5.4, 0.1, ["molecule", "of sugar"], WATER), (1e-7, 4.3, 0.16, "ball of casein", GRAIN), (1e-4, 4.3, 0.3, "fine sand", GRAIN)):
        c.segment((at(d), 3.7), (at(d), y), color="muted", width=0.7)
        grain(c, at(d), y, r, col)
        words(c, at(d), y + 0.55 + (0.2 if isinstance(n, list) else 0), n, size="small")
    for a, b, y, n, col in ((20e-9, 300e-9, 1.25, "viruses", VIOLET), (2e-6, 4e-6, 1.25, "drops of fat in milk", OIL), (400e-9, 700e-9, 2.4, "light that we see", BLUE), (10e-6, 24e-6, 2.4, "starch from maize", GRAIN)):
        c.segment((at(a), y), (at(b), y), color=col, width=5)
        words(c, (at(a) + at(b)) / 2 + (0.35 if "maize" in n else 0), y - 0.38, n, size="small")
    says(c, 13.2, 0.3, "measured sizes, rounded")
