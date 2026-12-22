"""P2, Chapter 12, fig:cor-plating-particles. One electron and one silver ion make one silver atom."""

from _p2_12 import WATER
from _p2_12_push import ELECTRON, electron

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import elements as el


@figure("p2-12-plating-particles", size=(FULL, 2.2), kind="particles",
        alt="Three pictures of the surface of the spoon, with rows of silver atoms. First a silver ion with one plus is in "
            "the water and one electron comes up through the metal. Then the ion touches the surface. At the end a silver "
            "atom without a charge sits on the surface, and the electron is gone into the metal.")
def strip(c):
    r = 0.42
    for n in range(3):
        x = 5.3 * n
        c.path([(x, 1.35), (x + 4.4, 1.35), (x + 4.4, 4.0), (x, 4.0)], closed=True, color=None, fill=tint(WATER, 0.75), layer=BACK)
        for j in range(2):
            for i in range(5):
                el.atom(c, (x + 0.44 + 0.88 * i, 0.15 + 0.8 * j), "Ag", r=r, show="none")
        p = [(x + 1.6, 3.1), (x + 2.2, 1.85), (x + 2.2, 1.7)][n]
        el.atom(c, p, "Ag", r=r, charge=1 if n < 2 else 0)
        if n == 0:
            c.arrow((p[0] + 0.25, p[1] - 0.5), (x + 2.1, 2.2), color="muted", width=1.0)
            electron(c, (x + 2.2, -0.75), 0.2)
            c.arrow((x + 2.65, -0.75), (x + 2.65, 0.0), color=ELECTRON, width=1.1)
        if n == 1:
            electron(c, (x + 2.2, 1.12), 0.2)
        c.text((x + 2.2, -1.45), ["one ion, one electron", "they meet", "one atom of silver"][n])
