"""B2, Chapter 4, fig:nad-error. A hydride goes to the ring and H+ into the water."""

import math

from _b2_04 import ELECTRON, SMALL, card, cross, electron, hook, page, ring, say
from chb.figlib import FULL, figure

H = 2.5


@figure("b2-04-error-hydrogen-atoms", size=(FULL, H), kind="drawing",
        alt="Two panels. Left, with a red cross: a ring takes two hydrogen atoms, each with one blue dot. Right, with a green hook: the ring takes "
            "one H with two blue dots, and another H without a dot, with a plus, goes down into the water.")
def draw(c):
    page(c, FULL, H)
    for x0, x1 in ((0.2, 6.5), (6.95, 13.25)):
        card(c, x0, 0.25, x1, 6.1)
    def atom(x, y, n):
        c.circle((x, y), 0.3, fill="white", width=1.1)
        say(c, x, y, "H" if n else r"$\mathrm{H^+}$", size="" if n else SMALL)
        for u in ((), (0,), (-0.14, 0.14))[n]:
            electron(c, x + u, y + 0.44)
    ring(c, 2.0, 2.4, 0.85, r"$\mathrm{NAD^+}$")
    for x, y in ((4.4, 4.3), (4.9, 2.9)):
        atom(x, y, 1)
        c.arrow((x - 0.45, y - 0.1), (2.95, 2.4 + 0.45 * (y - 2.4)), width=1.1)
    cross(c, 0.8, 5.4, 0.26)
    say(c, 3.6, 0.8, "two atoms, one electron each")
    ring(c, 8.75, 3.1, 0.85, r"$\mathrm{NAD^+}$")
    atom(11.2, 4.7, 2)
    c.arrow((10.75, 4.6), (9.45, 3.85), width=1.4, color=ELECTRON)
    say(c, 11.65, 4.7, "hydride", "right", ELECTRON)
    atom(11.4, 3.0, 0)
    c.arrow((11.4, 2.6), (11.4, 1.95), width=1.1)
    c.path([(9.9 + 0.1 * k, 1.75 + 0.08 * math.sin(k * 0.9)) for k in range(31)], color="#0E7490", width=1.5)
    say(c, 11.4, 1.35, "water", color="#0E7490")
    hook(c, 7.6, 5.4, 0.3)
    say(c, 10.1, 0.8, "one hydrogen with both electrons")
