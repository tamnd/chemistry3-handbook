"""E1, Chapter 1, fig:soa-skin-of-soap. The surface of water with no soap, with a little, and with enough."""

from _e1 import page, surfactant, water
from _e1_01 import STRUT
from _e1_tails import surface

from chb.figlib import FULL, figure


@figure("e1-01-skin-of-soap", size=(FULL, 2.1), kind="particles",
        alt="Three pieces of water with air above. The first has no soap. The second has four soap molecules at its surface, heads in the water and tails "
            "in the air, with free places between them. The third has twelve side by side with no free place, and two more in the water below.")
def skin_of_soap(c):
    page(c, FULL, 2.1)
    for x, n, words in ((2.15, 0, "no soap"), (6.73, 4, "a little"), (11.3, 12, "enough")):
        water(c, x - 2.0, 0.9, x + 2.0, 3.1)
        if n == 4:
            for dx, a in ((-1.2, 158), (-0.35, 118), (0.55, 52), (1.05, 24)):
                surfactant(c, (x + dx, 3.01), a, bend=0.4 * (a - 90))
        elif n:
            surface(c, x - 1.98, x + 1.98, 3.1, n, bend=14)
        c.text((x, 0.4), STRUT + words)
    surfactant(c, (10.2, 1.9), 25, bend=25)
    surfactant(c, (12.6, 1.4), 150, bend=-20)
    c.text((2.15, 4.4), STRUT + "air", color="mutedtext")
    c.text((2.15, 1.9), STRUT + "water", color="mutedtext")
