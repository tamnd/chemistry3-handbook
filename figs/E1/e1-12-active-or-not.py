"""E1, Chapter 12, fig:pil-active-or-not. Two tablets of 575 mg, one with 500 mg and one with 5 mg of active ingredient."""

import math

from _e1 import page
from _e1_12 import ACTIVE, HELPER, ellipse, tint, words

from chb.figlib import WIDE, figure

WHOLE = 575


@figure("e1-12-active-or-not", size=(WIDE, 1.95), kind="drawing",
        alt="Two round tablets of the same size. In the first a dark sector of 313 degrees, 87 percent, is the active ingredient, 500 of 575 mg. In the second the dark sector "
            "is a thin line of three degrees, 5 of 575 mg, 0.9 percent.")
def active_or_not(c):
    page(c, WIDE, 1.95)
    w = WIDE * 2.54
    for x, mg in ((0.27 * w, 500), (0.73 * w, 5)):
        p, r = (x, 2.95), 1.75
        part = 360 * mg / WHOLE
        assert (round(100 * mg / WHOLE, 1), round(part)) in ((87.0, 313), (0.9, 3))
        c.circle(p, r, color="ink", width=1.0, fill=tint(HELPER, 0.45))
        ring = ellipse(p, r, r, 90 - part, 90, max(2, int(part / 3)))
        c.path([p, *ring], closed=True, color=ACTIVE, width=0.5, fill=tint(ACTIVE, 0.12))
        if mg > 100:
            c.text((x + 0.25, 2.6), "500 mg", pos="center", color="white")
        else:
            c.segment((x + 0.03, 3.9), (x + 0.5, 3.9), color="ink", width=0.7)
            c.text((x + 0.55, 3.9), "5 mg", pos="right", gap=0)
        words(c, x, 0.65, f"tablet of {WHOLE} mg")
        words(c, x, 0.2, f"{100 * mg / WHOLE:.0f} percent is active" if mg > 100 else f"{100 * mg / WHOLE:.1f} percent is active", color="mutedtext")
    assert math.isclose(WHOLE - 500, 75)
