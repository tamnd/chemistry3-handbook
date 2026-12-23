"""O1, Chapter 3, fig:whe-pi. The lone pairs of water and the pi cloud of ethene, as rich places in space."""

import math

from _o1_03 import cloud, molecules, page, words

from chb.figlib import FULL, figure, models

COLOURS = "real"
WATER, ETHENE = molecules.structure("structures/water.yaml"), molecules.structure("structures/ethene.yaml")


@figure("o1-03-pairs-and-pi", size=(FULL, 2.1), kind="orbital",
        alt="On the left a ball model of water with two red eggs on the side of oxygen that is turned away from the hydrogens. On the right a ball model "
            "of ethene, with one long red cloud above the plane of its atoms and one below it.")
def pairs_and_pi(c):
    page(c, FULL, 2.1)
    turn, tilt, s, at = 55, 12, 0.95, (3.2, 2.35)
    a = math.radians(57)
    eggs = []
    for side in (1, -1):
        u = (0, math.cos(a), side * math.sin(a))
        v = (0, -math.sin(a) * side, math.cos(a))
        eggs.append(cloud(c, [0.95 * x for x in u], [[0.62 * x for x in u], [0.38 * x for x in v], (0.38, 0, 0)], turn, tilt, at, s))
    models.molecule(c, WATER, turn, tilt, s, at, more=eggs)
    words(c, 3.2, 0.35, "water: two lone pairs", "mutedtext")
    turn, tilt, s, at = 20, 14, 0.95, (9.7, 2.6)
    clouds = [cloud(c, (0, side * 0.85, 0), [(1.25, 0, 0), (0, 0.42, 0), (0, 0, 0.62)], turn, tilt, at, s) for side in (1, -1)]
    models.molecule(c, ETHENE, turn, tilt, s, at, more=clouds)
    words(c, 9.7, 0.35, "ethene: one cloud, two halves", "mutedtext")
