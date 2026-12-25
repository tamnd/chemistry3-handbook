"""B1, Chapter 9, fig:inh-opens. The ring of four opens on the oxygen of a serine, and nothing is thrown off."""

from _b1 import WRONG, page
from _b1_08 import say
from _b1_09 import above, molecule, protein_floor
from _b1_10 import arrow, bent
from chb.figlib import FULL, figure

ELECTRONS = "#1D4ED8"


def five(at, bonds, five_at, n):
    """The ring of five from its two corners at the ring of four: adds the atoms and the bonds."""
    x, y = five_at
    s, two, three = (x + 0.8, y + 0.32), (x + 1.32, (y + n[1]) / 2), (x + 0.8, n[1] - 0.32)
    at |= {"5": (x, y, ""), "n": (*n, "N"), "s": (*s, "S"), "2c": (*two, ""), "3c": (*three, ""), "m1": (two[0] + 0.62, two[1] + 0.36, "CH3"), "m2": (two[0] + 0.62, two[1] - 0.36, "CH3"),
           "acid": (three[0] + 0.62, three[1] - 0.36, "COO-")}
    bonds += [("5", "n"), ("5", "s"), ("s", "2c"), ("2c", "3c"), ("3c", "n"), ("2c", "m1"), ("2c", "m2"), ("3c", "acid")]


@figure("b1-09-penicillin-opens", size=(FULL, 2.8), kind="mechanism",
        alt="Left, a curved arrow goes from the oxygen of a serine to the carbon of the C=O group in the ring of four, and a second arrow from the red bond to the nitrogen. Right, the ring of four is open. The carbon of the C=O group sits on the oxygen "
            "of the serine, and the nitrogen has a hydrogen and is still part of the ring of five.")
def draw(c):
    page(c, FULL, 2.8)
    side = 0.85
    for k in range(2):
        x0 = 0.35 + 6.85 * k
        protein_floor(c, x0, x0 + 5.6, 0.75)
        a = (x0 + 2.1, 5.0)                                # the corner with the NH group
        at = {"6": (*a, ""), "nh": (a[0] - 0.68, a[1] + 0.35, "N"), "co": (a[0] - 1.36, a[1], ""), "coo": (a[0] - 1.36, a[1] - 0.72, "O"), "r": (a[0] - 2.0, a[1] + 0.35, "R")}
        bonds = [("6", "nh"), ("nh", "co"), ("co", "coo", 2), ("co", "r")]
        above(c, at["nh"], "H")
        if k == 0:
            n, seven = (a[0] + side, a[1] - side), (a[0], a[1] - side)
            c.polygon([a, (a[0] + side, a[1]), n, seven], fill="#FDE8E8", color=None, layer=1)
            five(at, bonds, (a[0] + side, a[1]), n)
            o = (seven[0] - 0.05, 2.35)
            at |= {"7": (*seven, ""), "7o": (seven[0] - 0.62, seven[1] - 0.36, "O"), "o": (*o, "OH"), "f": (o[0], 1.4, "")}
            bonds += [("6", "5"), ("6", "7"), ("7", "7o", 2), ("7", "n", 1, WRONG), ("o", "f")]
            for q in (-0.06, 0.06):
                c.circle((o[0] + q, o[1] + 0.21), 0.035, n=12, fill=ELECTRONS, color=None)
            bent(c, (o[0] + 0.05, o[1] + 0.32), (seven[0] + 0.05, seven[1] - 0.12), -0.22, ELECTRONS, 1.3)
            bent(c, (seven[0] + 0.45, seven[1] - 0.08), (n[0] - 0.06, n[1] - 0.24), -0.26, ELECTRONS, 1.3)
        else:
            f = (a[0] + 0.75, a[1] + 0.3)
            n = (f[0] + 0.12, f[1] - side)
            five(at, bonds, f, n)
            seven = (a[0] - 0.1, a[1] - 1.35)
            above(c, (n[0] - 0.36, n[1]), "H", 0)
            c.segment((n[0] - 0.24, n[1]), (n[0] - 0.15, n[1]), color="ink", width=1.3)
            at |= {"7": (*seven, ""), "7o": (seven[0] - 0.62, seven[1] + 0.2, "O"), "o": (seven[0] + 0.05, 2.45, "O"), "f": (seven[0] + 0.05, 1.4, "")}
            bonds += [("6", "5"), ("6", "7"), ("7", "7o", 2), ("7", "o", 1, WRONG), ("o", "f")]
        molecule(c, at, bonds)
        say(c, (x0 + 2.8, 0.35), ("the serine attacks", "tied to the enzyme")[k], "center", "mutedtext")
    arrow(c, (6.3, 3.6), (6.95, 3.6), "muted", 1.4)
