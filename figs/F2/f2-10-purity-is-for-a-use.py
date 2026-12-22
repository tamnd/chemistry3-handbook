"""F2, Chapter 10, fig:mel-use. Salt for a road, for the table and for a balance."""

import random

from _f2_04 import STEEL, WATER, tint
from _f2_10 import GOOD

from chb.figlib import FULL, figure

COLOURS = "real"
GREY, BROWN = "#9A958C", "#7A5A3A"


def lumps(c, x, w, h, n, size, rnd, dirt=0.0):
    """A heap of small cubes."""
    for _ in range(n):
        u = rnd.uniform(-1, 1)
        y = rnd.uniform(0, h * (1 - abs(u) ** 1.3))
        s = size * rnd.uniform(0.7, 1.2)
        dirty = rnd.random() < dirt
        c.rounded_rect(x + w * u - s / 2, y, x + w * u + s / 2, y + s, 0.02, fill=BROWN if dirty else "#F4F6F7" if dirt == 0 else "#DDD9D0", color=GREY, width=0.4)


@figure("f2-10-purity-is-for-a-use", size=(FULL, 2.3), panels=3, kind="drawing",
        alt="Three pictures. A heap of grey salt with brown grains in it, for a road. A shaker with white salt, for the table. A small bottle with a label that says standard, with a "
            "certificate, for a balance.")
def use(a, b, c):
    rnd = random.Random(9)
    for part in (a, b, c):
        part.view(-3.6, 3.6, -0.6, 5.8)
        part.segment((-3.4, 0), (3.4, 0), color=STEEL, width=1.0)
    lumps(a, 0, 3.0, 3.0, 420, 0.3, rnd, dirt=0.12)
    b.path([(-1.1, 0), (1.1, 0), (0.85, 3.6), (-0.85, 3.6)], closed=True, fill="white", width=0.9)
    b.path([(-1.04, 0.08), (1.04, 0.08), (0.93, 2.3), (-0.93, 2.3)], closed=True, fill="#EEF1F2", color=None)
    b.path([(-0.95, 3.6), (0.95, 3.6), (0.8, 4.5), (0.4, 4.85), (-0.4, 4.85), (-0.8, 4.5)], closed=True, fill=tint(STEEL, 0.5), width=0.9)
    for x in (-0.35, 0, 0.35):
        b.circle((x, 4.6), 0.07, fill="ink", color=None, n=14)
    c.rounded_rect(-1.5, 0, 1.5, 3.5, 0.2, fill="white", width=0.9)
    c.path([(-0.8, 3.5), (0.8, 3.5), (0.8, 3.95), (-0.8, 3.95)], closed=True, fill="white", width=0.9)
    c.rounded_rect(-1.05, 3.95, 1.05, 5.0, 0.1, fill=tint(WATER, 0.45), width=0.9)
    c.rounded_rect(-1.5, 0.7, 1.5, 2.8, 0.02, fill=tint(GOOD, 0.9), color=GOOD, width=0.8)
    for k, line in enumerate((r"$\mathrm{NaCl}$", "standard")):
        c.text((0, 2.4 - 0.75 * k), line, gap=0, size="footnotesize")
    a.caption, b.caption, c.caption = "for a road", "for the table", "for a balance"
