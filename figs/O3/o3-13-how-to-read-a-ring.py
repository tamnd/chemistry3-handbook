"""O3, Chapter 13: how to read a ring."""

import math

from _o3_13 import GREY, IN, IODINE, came, camera, lines, page, words
from chb.figlib import FULL, figure


@figure("o3-13-how-to-read-a-ring", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A map of speeds. Circles at 500 and 1000 m/s and a dashed one at 1250 m/s. Point P lies on the right at 1000 m/s, "
            "point Q on the left at 400 m/s, and point R at 1000 m/s, 60 degrees up from the right. An arrow goes from the middle "
            "to each of them.")
def how_to_read_a_ring(c):
    page(c, FULL, 2.75)
    x, y, r = 6.2, 3.45, 3.0
    camera(c, x, y, r)
    k = r / 1250
    for v in (500, 1000):
        c.circle((x, y), v * k, color=GREY, width=0.5)
        words(c, x, y - v * k - 0.24, f"{v:,}", "mutedtext", size="footnotesize")
    came(c, x, y, r, "partner", IN, 1.2)
    for name, v, a, d in (("P", 1000, 0, (0.05, 0.36)), ("Q", 400, 180, (0, 0.36)), ("R", 1000, 60, (0.42, 0.05))):
        p = x + v * k * math.cos(math.radians(a)), y + v * k * math.sin(math.radians(a))
        c.arrow((x, y), p, color=IODINE, width=1.3)
        c.circle(p, 0.1, fill=IODINE, color="white", width=0.6, layer=3)
        words(c, p[0] + d[0], p[1] + d[1], name)
    lines(c, 11.55, 5.7, ["direction from the middle:", "direction of flight"])
    lines(c, 11.55, 4.3, ["distance from the middle:", "speed"])
    lines(c, 11.55, 1.6, ["dashed circle: the largest", "speed, here 1,250 m/s"], "mutedtext")
