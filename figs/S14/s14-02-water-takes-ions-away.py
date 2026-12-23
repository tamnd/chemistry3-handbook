"""S14, Chapter 2, fig:giv-water-takes-ions-away. Water molecules at the edge of a crystal, and two ions with their coats."""

import math

from _s14_02 import MARK, STRUT, ion, page, tint

from chb.figlib import FILL, FULL, figure

O, H = 0.21, 0.14


def water(c, x, y, turn):
    """A water molecule. turn is the direction in degrees in which its two H point; the O points the other way."""
    for s in (-52, 52):
        a = math.radians(turn + s)
        p = (x + 0.25 * math.cos(a), y + 0.25 * math.sin(a))
        c.circle(p, H, fill="white", color="ink", width=0.7)
    c.circle((x, y), O, fill="#C7CDD4", color="ink", width=0.7)
    c.label((x, y), r"\mathrm{O}", pos="center", size="tiny")


def coat(c, x, y, plus, n, d, start=0):
    for k in range(n):
        a = start + 360 * k / n
        out = math.radians(a)
        water(c, x + d * math.cos(out), y + d * math.sin(out), a if plus else a + 180)


@figure("s14-02-water-takes-ions-away", size=(FULL, 2.35), kind="particles",
        alt="Left, the edge of a crystal of salt with plus and minus ions in rows, and water molecules in front of it. Right, a sodium ion and a chloride ion in the water. "
            "Round the sodium ion all the oxygen ends point inward. Round the chloride ion the hydrogen ends point inward.")
def water_takes_ions_away(c):
    page(c, FULL, 2.35)
    c.path([(0.1, 0.85), (13.3, 0.85), (13.3, 5.85), (0.1, 5.85)], closed=True, color=None, fill=tint("#7FB7E6", 0.86), layer=FILL)
    d = 0.82
    for i in range(6):
        for j in range(4):
            if (i, j) in ((1, 3), (4, 3), (0, 3)):
                continue
            plus = (i + j) % 2 == 0
            ion(c, 0.6 + d * j, 5.4 - d * i, plus, 0.28 if plus else 0.4)
    # molecules at the edge: O to a plus, H to a minus
    water(c, 3.0, 5.4 - 0.0 * d, 180)
    water(c, 2.95, 4.62, 0)
    water(c, 3.98, 5.4 - 2 * d, 180)
    water(c, 3.98, 5.4 - 3 * d - 0.05, 0)
    water(c, 2.98, 5.4 - 4 * d, 0)
    water(c, 3.95, 1.3, 0)
    # the way out
    c.arrow((4.35, 3.3), (5.35, 3.3), color=MARK, width=2.0)
    ion(c, 6.85, 3.45, True, 0.32, "Na^{+}", size="scriptsize")
    coat(c, 6.85, 3.45, True, 6, 0.78, 30)
    ion(c, 10.7, 3.3, False, 0.5, "Cl^{-}")
    coat(c, 10.7, 3.3, False, 6, 1.06, 0)
    for x, y, t in ((5.0, 5.3, 70), (8.75, 5.2, 200), (8.7, 1.5, 20), (5.1, 1.45, 300), (12.8, 5.3, 250), (12.75, 1.4, 130), (8.7, 3.3, 100), (11.0, 5.4, 330)):
        water(c, x, y, t)
    c.text((1.9, 0.4), STRUT + "the crystal")
    c.text((6.85, 0.4), STRUT + "oxygen ends inward")
    c.text((10.75, 0.4), STRUT + "hydrogen ends inward")
