"""T6, Chapter 9, section 5. Four forms with the same outer width, and the volume over surface of each."""

# names
import math

from _t6 import page, says, tint, words
from _t6_09 import CLAY, METAL, bead, same

from chb.figlib import FULL, figure
# end

H = 2.7


def tablet(c, x, y, r, h, holes):
    """A short cylinder that stands, seen a little from above, with holes from top to bottom."""
    e = 0.36
    arc = [math.pi + math.pi * i / 30 for i in range(31)]
    c.path([(x + r * math.cos(a), y + h + e * r * math.sin(a)) for a in reversed(arc)] + [(x + r * math.cos(a), y + e * r * math.sin(a)) for a in arc], closed=True, fill=tint(CLAY, 0.4), color=CLAY, width=1.2)
    c.path([(x + r * math.cos(2 * a), y + h + e * r * math.sin(2 * a)) for a in arc], closed=True, fill=tint(CLAY, 0.65), color=CLAY, width=1.2)
    for u, v, q in holes:
        c.path([(x + u + q * math.cos(2 * a), y + h + e * (v + q * math.sin(2 * a))) for a in arc], closed=True, fill=tint(CLAY, 0.05), color=CLAY, width=0.8)


@figure("t6-09-forms-of-catalyst", size=(FULL, H), kind="drawing",
        alt="Four forms, each 4 millimetres wide. A full bead with L of 0.67 millimetres. A ring with a hole of 2 millimetres and L of 0.40. A wheel with seven holes of 0.8 millimetres and L of 0.26. A bead that is cut open: only a shell of 0.2 millimetres is dark and holds metal, and L is 0.18.")
def way(c):
    page(c, FULL, H)
    s, xs, y = 0.6, (1.75, 5.1, 8.45, 11.75), 4.35
    r = 2 * s
    bead(c, xs[0], y, r, spots=50)
    tablet(c, xs[1], y - 1.2, r, 4 * s, ((0, 0, 1 * s),))
    ring7 = [(0, 0, 0.4 * s)] + [(1.25 * s * math.cos(math.pi / 3 * i), 1.25 * s * math.sin(math.pi / 3 * i), 0.4 * s) for i in range(6)]
    tablet(c, xs[2], y - 1.2, r, 4 * s, ring7)
    c.circle((xs[3], y), r, fill=METAL, color=METAL, width=0.8)
    c.circle((xs[3], y), 0.9 * r, fill=tint(CLAY, 0.75), color=None, width=0)
    v = lambda n, q: math.pi * (4 - n * q * q) * 4
    a = lambda n, q: 16 * math.pi + n * 2 * math.pi * q * 4 + 2 * math.pi * (4 - n * q * q)
    same(v(1, 1) / a(1, 1), 0.40, 2)
    same(v(7, 0.4) / a(7, 0.4), 0.26, 2)
    same((1 - 0.9 ** 3) * 2 / 3, 0.18, 2)
    for x, t, n in zip(xs, ("full bead", "ring", "wheel", "shell"), ("0.67", "0.40", "0.26", "0.18")):
        words(c, x, 2.15, t)
        words(c, x, 1.55, f"$L = {n}$ mm")
    says(c, 13.35, 0.6, "computed, each form is 4 mm wide")
