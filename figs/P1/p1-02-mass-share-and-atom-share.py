"""P1, Chapter 2, fig:mol-two-shares. Hydrogen in water: its share of the atoms and its share of the mass."""

import math

from _p1_02 import ATOM, FACE, MOLE

from chb.figlib import FULL, figure

BY_ATOMS, BY_MASS = 2 / 3, 2 * ATOM["H"] / MOLE["water"]
assert f"{100 * BY_ATOMS:.0f}" == "67" and f"{100 * BY_MASS:.1f}" == "11.2"
OUT, IN = 1.25, 0.72


def ring(c, x, share):
    """A ring with the share of hydrogen in white from the top, clockwise, and the rest in the colour of oxygen."""
    for a, b, e in ((0, share, "H"), (share, 1, "O")):
        turn = [math.pi / 2 - 2 * math.pi * (a + (b - a) * k / 60) for k in range(61)]
        c.path([(x + OUT * math.cos(t), OUT * math.sin(t)) for t in turn]
               + [(x + IN * math.cos(t), IN * math.sin(t)) for t in reversed(turn)], closed=True, fill=FACE[e], width=0.8)


@figure("p1-02-mass-share-and-atom-share", size=(FULL, 1.9), kind="graph",
        alt="Two rings for water. Counted by atoms, hydrogen is 67 percent of the ring and oxygen 33 percent. By mass, "
            "hydrogen is 11.2 percent and oxygen 88.8 percent.")
def two_shares(c):
    for x, share, words, digits in ((0, BY_ATOMS, "of the atoms", 0), (7.0, BY_MASS, "of the mass", 1)):
        ring(c, x, share)
        c.text((x, 0), words.replace("of the ", ""))
        for a, b, e in ((0, share, "hydrogen"), (share, 1, "oxygen")):
            t = math.pi / 2 - math.pi * (a + b)
            side = "right" if math.cos(t) > 0 else "left"
            q = (x + (OUT + 0.15) * math.cos(t), (OUT + 0.15) * math.sin(t))
            if digits:                    # beside the ring, where the line of the words does not cross it
                q = (x + 0.95, 1.05) if e == "hydrogen" else (x - 1.1, -0.95)
            c.text((q[0], q[1] + 0.2), e, pos=side, gap=1)
            c.text((q[0], q[1] - 0.25), f"{100 * (b - a):.{digits}f} percent", pos=side, gap=1)
