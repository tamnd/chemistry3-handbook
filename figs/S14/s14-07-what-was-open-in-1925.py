"""S14, Chapter 7, fig:rng-open-in-1925. What people knew about the ring in 1925, and the width that did not decide."""

import math

from _s14 import MARK, page
from _s14_07 import CHAIR, FLAT, GREEN, RED

from chb.figlib import FULL, figure, models, tint

FLAT_WIDTH = 142 * math.sqrt(3)
BENT_WIDTH = 2 * 154 * math.sin(math.radians(109.4712 / 2))
assert abs(FLAT_WIDTH - 246) < 0.1 and round(BENT_WIDTH, 1) == 251.5
WORDS = (("known", GREEN, ("six carbon atoms in a ring", "six equal places")), ("open", RED, ("Flat or bent?", "Are all sides equally long?")))


@figure("s14-07-what-was-open-in-1925", size=(FULL, 2.0), kind="drawing",
        alt="Left, two boxes. Known: six carbon atoms in a ring, and six equal places. Open: flat or bent, and are all sides equally long. Right, a "
            "ruler for the width of the ring from one atom to the next but one: 246 pm for a flat ring, 252 pm for a bent ring, and 249 pm, "
            "measured, exactly between them.")
def was_open(c):
    page(c, FULL, 2.0)
    for k, (head, colour, lines) in enumerate(WORDS):
        y = 2.7 - 2.45 * k
        c.rounded_rect(0.1, y, 5.6, y + 2.2, 0.12, color=colour, width=1.3, fill=tint(colour, 0.94))
        c.text((0.35, y + 1.78), head, pos="right", gap=0, color=colour)
        for n, line in enumerate(lines):
            c.text((0.35, y + 1.12 - 0.6 * n), line, pos="right", gap=0, size="small")

    def at(d):
        return 7.0 + 0.9 * (d - 246)

    c.text((9.7, 4.6), "width of the ring in pm", size="small")
    c.segment((at(245.4), 1.75), (at(252.6), 1.75), width=1.1)
    for d in range(246, 253):
        c.segment((at(d), 1.75), (at(d), 1.75 + (0.22 if d % 3 == 0 else 0.13)), width=0.9)
    for d, points, word in ((246, FLAT, "flat"), (252, CHAIR, "bent")):
        p = [models._place(q, turn=18, tilt=20, at=(at(d), 3.1), scale=0.55)[0] for q in points]
        c.polygon(p, width=1.2)
        c.text((at(d), 1.42), str(d), size="small")
        c.text((at(d), 0.95), word, size="small")
    c.arrow((at(249), 2.95), (at(249), 2.05), color=MARK, width=1.6)
    c.text((at(249), 3.25), "measured", size="small", color=MARK)
    c.text((at(249), 1.42), "249", size="small", color=MARK)
