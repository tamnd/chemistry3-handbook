"""P1, Chapter 11, fig:sha-two-kinds-of-places. Five groups: the measured molecule and the pyramid that is almost as good."""

import numpy as np
from _p1_11 import BEST

from chb.figlib import WIDE, domains, figure, models, molecules

PF5 = molecules.structure("structures/phosphorus-pentafluoride.yaml")


def pyramid(below):
    """Five unit vectors: one up, and four on a square that lies `below` degrees under the middle."""
    b = np.radians(below)
    return [(0, 1, 0)] + [(np.cos(b) * np.sin(a), -np.sin(b), np.cos(b) * np.cos(a)) for a in np.radians([15, 105, 195, 285])]


LOW = min((domains.energy(pyramid(d)), d) for d in np.arange(0, 40, 0.05))
assert round(LOW[0], 4) == 6.4837 and round(LOW[0] - BEST[5], 3) == 0.009


@figure("p1-11-two-kinds-of-places", size=(WIDE, 2.3), panels=2, share=False, kind="molecule-3d",
        alt="Left a model of phosphorus pentafluoride. Three F lie on a flat triangle round the P with angles of 120 "
            "degrees, one F is above and one below, at 90 degrees to the triangle. Right an atom A with five X as a pyramid "
            "on a square.")
def two_kinds_of_places(a, b):
    ends = [1, 3, 4, 5, 6]                                  # the P is atom 2 of the record
    pole = [n for n in ends if any(domains.angle(PF5, n, 2, m) > 170 for m in ends if m != n)]
    ring = [n for n in ends if n not in pole]
    assert len(pole) == 2 and round(domains.angle(PF5, ring[0], 2, ring[1])) == 120
    turn, tilt = 104, 18
    seen = {n: models.view(np.array(models.mo.solid(PF5)[1][n - 1]), turn, tilt) for n in ring}
    right = max(ring, key=lambda n: seen[n][0])
    front = max((n for n in ring if n != right), key=lambda n: seen[n][2])
    domains.molecule(a, PF5, turn=turn, tilt=tilt, scale=0.92,
                     angles=[(pole[0], 2, right, r"90^\circ"), (right, 2, front, r"120^\circ", 0.95)])
    a.caption = "two places on top and below, three round"
    domains.groups(b, 5, places=np.array(pyramid(LOW[1])), turn=25, tilt=14, scale=1.05)
    b.caption = "a pyramid on a square"
