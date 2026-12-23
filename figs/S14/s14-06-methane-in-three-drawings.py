"""S14, Chapter 6, fig:shp-methane-in-three-drawings. Lines with a wedge, balls and sticks, and balls that touch."""

import numpy as np
from _s14 import page
from _s14_06 import filled, on_paper, shape, stereo

from chb.figlib import FULL, figure


@figure("s14-06-methane-in-three-drawings", size=(FULL, 1.9), kind="molecule-3d",
        alt="Methane in three drawings from one side: letters with two plain lines, a wedge and dashes; balls and sticks; and large balls "
            "that cut into each other, with no sticks. Under each stands what it shows and what it hides.")
def three(c):
    page(c, FULL, 1.9)
    way = on_paper(20)
    stereo(c, (2.3, 2.75), ("H", "H", "H", "H"), bond=1.2)
    shape(c, 4, places=way, bond=1.35, centre="C", ends="H", turn=0, tilt=0, scale=0.98, at=(6.75, 2.75))
    filled(c, np.concatenate([[(0, 0, 0)], 1.087 * way]), "CHHHH", 0, 0, 0.72, (11.2, 2.8))
    for x, a, b in ((2.3, "shows: which atom is in front", "hides: size"), (6.75, "shows: the angles", "hides: how near the atoms are"),
                    (11.2, "shows: size", "hides: the bonds")):
        c.text((x, 0.72), a, size="footnotesize")
        c.text((x, 0.3), b, size="footnotesize", color="mutedtext")
