"""B3, Chapter 2, fig:dhm-check-pairing. Three wrong pairs at 8, 14 and 24 kJ/mol on the line of the share of errors at 37 degrees C."""

import math

from _b3 import EDGE, WRONG, page
from _b3_01 import words
from _b3_02_price import frame, share
from chb.figlib import FULL, figure


@figure("b3-02-check-what-pairing-can-do", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="The falling line of the share of errors from 0 to 30 kilojoules per mole with fine marks between the powers of ten. The points a, b and c stand at 8, 14 and 24.")
def what_pairing_can_do(c):
    page(c, FULL, 3.1)
    at = frame(c, 1.3, 5.5, (0, 30), 5, [0, 5, 10, 15, 20, 25, 30])
    for k in range(-5, 0):
        for m in range(2, 10):
            p = at(0, k + math.log10(m))
            c.segment(p, (p[0] + (0.2 if m == 5 else 0.11), p[1]), color=EDGE, width=0.7)
    for k in range(31):
        p = at(k, -5)
        c.segment(p, (p[0], p[1] + 0.1), color=EDGE, width=0.7)
    for name, price in (("a", 8), ("b", 14), ("c", 24)):
        p = at(price, math.log10(share(price)))
        c.path([at(0, math.log10(share(price))), p, at(price, -5)], color=WRONG, width=0.9, dash="dashed")
        c.circle(p, 0.12, fill=WRONG, color="white", width=0.8)
        words(c, p[0] + 0.22, p[1] + 0.24, name, colour=WRONG)
    words(c, 13.1, 0.45, "price of the wrong pair, kJ/mol", "left")
