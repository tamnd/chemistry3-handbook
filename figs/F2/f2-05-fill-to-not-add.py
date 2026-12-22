"""F2, Chapter 5, fig:mak-fill-to-not-add. Salt and 250 mL of water beside salt and water up to the ring: the difference in the neck."""

import math

from _f2_05 import DEEP, PUSH, STEEL, WATER, flask, rise

from chb.figlib import FULL, figure

NECK = 1.5                                          # cm
# The volume that 1 mol of salt adds to water at 20 degrees, from Table A-4 of Rogers and Pitzer (1982): mL/g for 0.1 and 0.25 mol in 1 kg.
ADDS = [((1000 + b * 58.44) * v - 1000 / 0.998204) / b for b, v in ((0.1, 0.997620), (0.25, 0.991564))]
EXTRA = 0.0375 * (ADDS[0] + (ADDS[1] - ADDS[0]) * 0.05 / 0.15)
HIGH = rise(EXTRA, NECK)
assert abs(EXTRA - 0.63) < 0.01 and abs(HIGH - 3.5) < 0.06 and round(100 * EXTRA / 250, 2) == 0.25


def neck(c, x, y, over, k=3.0):
    """The neck at k times its size; over is in cm."""
    r, h = k * NECK / 2, 6.4
    c.path([(x - r, y), (x + r, y), (x + r, y + 0.5 * h + k * over), (x - r, y + 0.5 * h + k * over)], closed=True, color=None, fill=DEEP)
    c.segment((x - r, y + 0.5 * h + k * over), (x + r, y + 0.5 * h + k * over), color=WATER, width=0.9)
    for s in (-1, 1):
        c.segment((x + s * r, y), (x + s * r, y + h), width=1.1)
    c.segment((x - 1.18 * r, y + 0.5 * h), (x + 1.18 * r, y + 0.5 * h), width=1.3)
    return r, y + 0.5 * h


@figure("f2-05-fill-to-not-add", size=(FULL, 2.75), panels=2, kind="drawing",
        alt="Two flasks of 250 millilitres with the same salt, each with its neck drawn at three times the size. In a, after 250 millilitres of water, "
            "the liquid stands 3.5 millimetres above the ring. In b, filled up with water, it stands at the ring.")
def fill_to(a, b):
    for c, over, cap in ((a, HIGH / 10, "salt and 250 mL of water"), (b, 0.0, "salt, and water up to the ring")):
        c.view(-5.5, 13.5, -0.6, 18.4)
        p = flask(c, (0, 0), 250, fill=DEEP, over=over)
        mark = p.port("mark")[1]
        r, y = neck(c, 9.3, mark - 5.6, over)
        c.circle((0, mark), 1.35, fill=None, color=STEEL, width=0.8)
        for s in (-1, 1):
            c.segment((1.35 * math.cos(math.radians(50)), mark + s * 1.35 * math.sin(math.radians(50))), (9.3 - 1.25 * r, y + s * 3.1), color=STEEL,
                      width=0.6)
        if over:
            c.arrow((9.3 + 1.35 * r, y - 1.4), (9.3 + 1.35 * r, y), color=PUSH, width=0.8)
            c.arrow((9.3 + 1.35 * r, y + 3 * over + 1.4), (9.3 + 1.35 * r, y + 3 * over), color=PUSH, width=0.8)
            c.text((9.3, y - 3.4), f"{HIGH:.1f} mm too high", pos="below", color=PUSH, gap=0)
        else:
            c.text((9.3, y - 3.4), "at the ring", pos="below", gap=0)
        c.caption = cap
