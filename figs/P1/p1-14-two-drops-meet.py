"""P1, Chapter 14, fig:sti-two-drops-meet. Two drops of oil become one, and the border with the water becomes smaller."""

from _p1_14 import PULL
from _p1_14b import GREY

from chb.figlib import FULL, figure, tint

R1, R2 = 1.5, 1.5 * 2 ** (1 / 3)
LESS = 100 * (1 - R2 ** 2 / (2 * R1 ** 2))
assert round(LESS) == 21 and abs(R2 ** 3 / (2 * R1 ** 3) - 1) < 1e-12


@figure("p1-14-two-drops-meet", size=(FULL, 1.9), kind="drawing",
        alt="Two equal drops of oil in water, and an arrow to one drop with the same volume as both. The border between oil and "
            "water is marked. For the two drops it is set to 100 percent, and for the one drop it is 79 percent.")
def two_drops(c):
    c.rounded_rect(-0.2, -2.4, 18.2, 2.4, 0.3, fill=tint("#1D4ED8", 0.93), width=0.8)
    for x, r in ((2.0, R1), (5.4, R1), (13.0, R2)):
        c.circle((x, 0), r, fill=GREY, color=PULL, width=2.6)
        c.text((x, 0), "oil", pos="center", halo=False)
    c.arrow((7.7, 0), (10.2, 0), width=1.6)
    c.text((0.2, -2.05), "water", pos="right", halo=False)
    c.text((3.7, 2.02), r"border: 100 \%", pos="center", color=PULL, halo=False)
    c.text((13.0 + R2 + 0.3, 0), r"border: 79 \%", pos="right", color=PULL, halo=False)
    c.view(-0.4, 18.4, -2.5, 2.5)
