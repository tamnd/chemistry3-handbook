"""F3, Chapter 13, fig:con-one-doubt-in-two-constants. What was known of the Avogadro and the Planck constant before the vote: a long, thin cloud.

The dots are drawn at random from the two uncertainties of the text: 10 parts in a thousand million for each constant (_f3_13c.py), and 0.45
for the product, which the molar mass of carbon-12 took over in 2019 (SI Brochure, 9th edition, resolution 1 of 2018).
"""

import random

from _f3_13 import DOUBT, FIXED, READ
from _f3_13c import GONE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ALONE, PRODUCT = round(GONE[-1][1]), 0.45
assert ALONE == 10
_rng = random.Random(5)
CLOUD = []
for _ in range(260):
    h = _rng.gauss(0, ALONE)
    CLOUD.append((h, _rng.gauss(0, PRODUCT) - h))
END = 40
assert max(abs(v) for p in CLOUD for v in p) < END


@figure("f3-13-one-doubt-in-two-constants", size=(WIDE, 2.75), aspect="auto", kind="graph",
        alt="A square with the Planck constant to the right and the Avogadro constant upwards, both from minus 30 to 30 parts in a thousand million. Many dots lie "
            "on a thin line from the upper left to the lower right. For one constant the standard uncertainty is 10 to each side, and for the product 0.45. A ring in the middle is the pair that was fixed.")
def one_doubt_in_two_constants(c):
    f = ph.Frame(c, (-56, 95), (-56, 43))
    c.path([f(-END, -END), f(END, -END)], width=0.8)
    c.path([f(-END, -END), f(-END, END)], width=0.8)
    for v in (-30, -20, -10, 0, 10, 20, 30):
        c.tick(f(v, -END))
        c.label(f(v, -END), f"{v:+d}" if v else "0", pos="below", size="footnotesize", gap=4)
        c.path([f(-END, v), f(-END - 1.2, v)], width=0.7)
        c.label(f(-END, v), f"{v:+d}" if v else "0", pos="left", size="footnotesize", gap=5)
    for h, n in CLOUD:
        c.point(f(h, n), color=READ, r=0.9)
    c.point(f(0, 0), color=FIXED, r=3.2, hollow=True)
    c.text(f(4, 4), "fixed in 2019", pos="right", gap=0, color=FIXED)
    c.arrow(f(0, 21), f(-ALONE, 21), color=DOUBT, width=0.9)
    c.arrow(f(0, 21), f(ALONE, 21), color=DOUBT, width=0.9)
    c.text(f(ALONE + 2.5, 21), "each constant: 10 to each side", pos="right", gap=0, color=DOUBT)
    c.text(f(21, -14), "the product: 0.45 to each side", pos="right", gap=0, color=DOUBT)
    c.path([f(20, -14.4), f(16.3, -15.3)], color=DOUBT, width=0.7)
    c.text(f(0, -54), "Planck constant", pos="center")
    c.text(f(-END, 42.2), "Avogadro constant", pos="right", gap=0)
