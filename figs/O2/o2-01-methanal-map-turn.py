"""O2, Chapter 1, fig:mov-map-turn. The charge map of methanal from three sides. interactive/methanal-map-turn turns it."""

import numpy as np
from _o2 import page
from _o2_01 import say
from _o2_charge import chargemap, strip
from _o2_numbers import METHANAL

from chb import molecule as mo
from chb.figlib import FULL, figure, molecules

H = 2.0
Q = METHANAL["dipole_D"] / (4.80 * METHANAL["length_A"])
M = molecules.structure("structures/formaldehyde.yaml")
FLAT = [(x, z, y) for x, y, z in np.asarray(mo.solid(M)[1])]          # the plane of the molecule lies like a table


@figure("o2-01-methanal-map-turn", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three views of the skin of methanal. From the edge the molecule is flat, blue at the left end and red at the right end. Half from above, the carbon atom comes into view in the blue part. "
            "From straight above, the carbon atom lies open in the blue part, and nothing stands in front of it.")
def turn(c):
    page(c, FULL, H)
    for x, tilt, words in ((2.3, 0, "from the edge"), (6.75, 45, "half from above"), (11.2, 90, "from above")):
        chargemap(c, M, {1: Q, 2: -Q}, at=(x, 3.1), scale=0.68, tilt=tilt, xyz=FLAT)
        say(c, x, 1.05, words)
    strip(c, 5.0, 0.2, 3.4)
