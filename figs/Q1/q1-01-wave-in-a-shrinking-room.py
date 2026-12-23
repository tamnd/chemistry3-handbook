"""Q1, Chapter 1, fig:col-shrinking-room. Half a wave in rooms of three sizes, and what each step costs."""

import math

from _q1 import GREY, KINETIC, PLUS, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROOMS = ((4.4, "1", "1", "1"), (2.2, "1/2", "2", "4"), (1.1, "1/4", "4", "16"))


@figure("q1-01-wave-in-a-shrinking-room", size=(FULL, 2.35), kind="drawing", aspect="auto",
        alt="Three rooms between two walls, each half as wide as the one before, with half a wave in each. Under them a table: the "
            "wavelength is 1, one half and one quarter, the momentum 1, 2 and 4, and the energy of motion 1, 4 and 16. Bars show the "
            "energies.")
def shrinking(c):
    page(c, FULL, 2.35)
    for (w, lam, p, e), x in zip(ROOMS, (3.9, 8.5, 11.9), strict=True):
        a, b, y = x - w / 2, x + w / 2, 3.4
        for q, d in ((a, -1), (b, 1)):
            c.polygon([(q, y - 0.15), (q + 0.16 * d, y - 0.15), (q + 0.16 * d, 5.5), (q, 5.5)], fill=tint(GREY, 0.4), color=None)
        c.segment((a, y), (b, y), color="muted", width=0.6)
        c.path([(a + w * i / 60, y + 1.5 * math.sin(math.pi * i / 60)) for i in range(61)], color=PLUS, width=1.7)
        ph.dimension(c, (a, y - 0.35), (b, y - 0.35), None)
        for yy, word, colour in ((2.3, lam, "ink"), (1.5, p, "ink"), (0.7, e, KINETIC)):
            c.text((x, yy), STRUT + word, pos="center", color=colour)
        c.polygon([(x + 0.4, 0.55), (x + 0.4 + 0.06 * int(e), 0.55), (x + 0.4 + 0.06 * int(e), 0.85), (x + 0.4, 0.85)],
                  fill=KINETIC, color=None)
    for yy, word in ((2.3, "wavelength"), (1.5, "momentum"), (0.7, "energy")):
        c.text((0.1, yy), STRUT + word, pos="right", gap=0)
        c.segment((0.1, yy + 0.4), (13.35, yy + 0.4), color=tint(GREY, 0.6), width=0.5)
