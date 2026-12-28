"""B3, Chapter 14, fig:cpr-one-in-sixteen. Places that are left in our genome: 2 * 3.055e9, then one in 16, then one in 4^10 twice. Computed."""

import math

from _b3 import EDGE, GREY, RNA, page
from _b3_01 import words
from _b3_numbers import LETTERS
from chb.figlib import FULL, figure

ORANGE = "#B45309"
ALL = 2 * LETTERS["human, one set"]
STEPS = (("all places on both strands", ALL, "6.1 billion", EDGE), ("GG beside it", ALL / 16, "380 million", ORANGE), ("the first ten letters fit too", ALL / 16 / 4**10, "364", RNA), ("all twenty letters fit", ALL / 16 / 4**20, "0.00035", RNA))


@figure("b3-14-one-in-sixteen", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Four bars on a scale of powers of ten. All places on both strands: 6.1 billion. With GG beside them: 380 million. With the first ten letters fitting too: 364. With all twenty letters: 0.00035, which is far to the left of the dashed line at one place.")
def one_in_sixteen(c):
    page(c, FULL, 2.35)
    x0, wide, foot = 4.9, 8.2, 0.95

    def at(v):
        return x0 + wide * (math.log10(v) + 4) / 14
    for p, t in ((-4, "0.0001"), (-2, ""), (0, "1"), (2, ""), (4, "10,000"), (6, ""), (8, "100 million"), (10, "")):
        u = at(10**p)
        c.segment((u, foot), (u, foot - 0.1), color=EDGE, width=0.8)
        if t:
            words(c, u, foot - 0.12, t, "below", gap=1)
        c.segment((u, foot), (u, 5.6), color="#E2E5E9" if p else GREY, width=0.6 if p else 1.2, **({} if p else {"dash": "dashed"}))
    c.segment((x0, foot), (x0 + wide, foot), color=EDGE, width=1.0)
    for k, (name, v, number, ink) in enumerate(STEPS):
        y = 5.1 - 1.12 * k
        words(c, x0 - 0.25, y, name, "left")
        c.polygon([(x0, y - 0.2), (at(v), y - 0.2), (at(v), y + 0.2), (x0, y + 0.2)], fill=ink, color=None)
        inside = k == 0 or k == 1
        words(c, at(v) + (-0.1 if inside else 0.1), y, number, "left" if inside else "right", "white" if inside else ink)
        if k:
            old, new = at(STEPS[k - 1][1]), at(v)
            c.arrow((old - 0.02, y + 0.56), (new, y + 0.56), color=GREY, width=1.0)
            place = ((new - 0.12, y + 0.56, "one in 16", "left"), (11.0, y + 0.2, "one in a million", "center"), (old + 0.12, y + 0.56, "one in a million", "right"))[k - 1]
            words(c, *place, GREY)
