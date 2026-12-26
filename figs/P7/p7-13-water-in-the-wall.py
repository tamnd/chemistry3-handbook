"""P7, Chapter 13, fig:pwr-water-in-the-wall. Ions carry water to the oxygen side, and some of it walks back."""

import math

from _p7_13 import BACK, MARK, STRUT, WATER, box, ion, page, tint

from chb.figlib import FULL, figure


def molecule(c, x, y, a):
    """A small sign for one molecule of water; a is the direction of its open side in degrees."""
    for d in (-52, 52):
        t = math.radians(a + d)
        c.circle((x + 0.15 * math.cos(t), y + 0.15 * math.sin(t)), 0.075, width=0.6, fill="white", layer=MARK)
    c.circle((x, y), 0.13, color="#B91C1C", width=0.6, fill=tint("#DC2626", 0.45), layer=MARK)


@figure("p7-13-water-in-the-wall", size=(FULL, 2.4), kind="particles",
        alt="A wide wall between a hydrogen side on the left and an oxygen side on the right. In its upper half two positive ions go to the right, and each one has three molecules of water around it. In the lower half single molecules of water "
            "go back to the left. The wall is pale at the left, where it dries, and darker at the right, where it is wet.")
def water(c):
    page(c, FULL, 2.4)
    x0, x1, y0, y1 = 3.0, 10.4, 0.9, 5.2
    n = 24
    for k in range(n):
        box(c, x0 + (x1 - x0) * k / n, y0, x0 + (x1 - x0) * (k + 1) / n, y1, colour=None, fill=tint(WATER, 0.93 - 0.33 * k / n), layer=BACK)
    box(c, x0, y0, x1, y1, width=0.9)
    for x in (4.3, 7.5):
        ion(c, x, 4.0, 1, 0.2)
        for a in (100, 220, 340):
            t = math.radians(a)
            molecule(c, x + 0.46 * math.cos(t), 4.0 + 0.46 * math.sin(t), a)
        c.arrow((x + 0.8, 4.0), (x + 2.0, 4.0), width=1.6, layer=MARK)
    for x, y in ((9.4, 2.35), (6.6, 1.95)):
        molecule(c, x, y, 90)
        c.arrow((x - 0.35, y), (x - 1.5, y), width=1.6, color=WATER, layer=MARK)
    c.text((6.7, 2.95), STRUT + "carried along")
    c.text((6.7, 1.3), STRUT + "walks back")
    for x, a, b in ((1.5, "hydrogen side", "dries"), (11.95, "oxygen side", "wet")):
        c.text((x, 3.35), STRUT + a)
        c.text((x, 2.8), STRUT + b)
    c.text((6.7, 5.65), STRUT + "wall")
