"""I2, Chapter 4, fig:cfs-pull. Two opposite charges leave the octahedron and a square is left. Computed with the cloud of nickel(II)."""

import numpy as np
from _i2_04 import AIMS, BETWEEN, RING, energies, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
ROWS = (("x2-y2", "x^2-y^2", AIMS), ("xy", "xy", BETWEEN), ("xz", "xz,\\,yz", BETWEEN), ("z2", "z^2", AIMS))


def levels(far):
    """The energies when the two charges on the z axis are far times as far away as the four others."""
    return energies(RING + ((0, 0, far), (0, 0, -far)))


@figure("i2-04-pull-two-away", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A graph of the energies of the five d orbitals against the distance of the two charges on the z axis, from the same distance as the others to three times "
            "that. The upper pair opens at once: x squared minus y squared climbs from 0.6 to 2.0 and z squared falls from 0.6 to minus 1.1. Of the lower three, xy "
            "climbs to 1.0 and xz with yz falls to minus 0.9.")
def pull_two_away(c):
    page(c, FULL, 3.1)
    g = ph.Frame(c, (1, 3), (-1.5, 2.3), box=(1.5, 1.2, 9.3, 7.3))
    g.axes("", "", "", "", xticks=(1, 1.5, 2, 2.5, 3), yticks=(-1, 0, 1, 2), over=0.15)
    xs = np.linspace(1, 3, 61)
    seen = [levels(x) for x in xs]
    end = energies(RING)
    for name, words, hue in ROWS:
        ys = [e[name] for e in seen]
        g.curve((xs, ys), color=hue)
        at = g(3, ys[-1])
        lift = {"xz": 0.12, "z2": -0.12}.get(name, 0)
        c.label((at[0] + 0.2, at[1] + lift), rf"\mathrm{{d}}_{{{words}}}", pos="right", gap=0, color=hue)
        c.label((at[0] + 2.7, at[1] + lift), f"{end[name]:+.1f}", pos="right", gap=0, color=hue)
    for e in seen:
        assert abs(e["x2-y2"] - e["xy"] - 1) < 1e-9 and abs(sum(e.values())) < 1e-9
    c.text((12.3, 7.45), "gone:", gap=0, color="muted")
    c.text((1.5, 7.65), "energy, in gaps of the octahedron", pos="right", gap=0)
    c.text((5.4, 0.35), "distance of the two charges, in distances of the four", gap=0)
