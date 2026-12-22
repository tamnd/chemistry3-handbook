"""F4, Chapter 6, fig:dep-saw. From the slanted drawing of butane to the circle of Newman, by moving the eye onto the bond."""

import numpy as np
from _f4_06 import page, spokes

from chb.figlib import FULL, figure, molecules

ANGLE = 60


@figure("f4-06-sawhorse-to-circle", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="Three drawings of butane with the turn angle 60 degrees. First the middle bond is a long slanted line, with three "
            "bonds at each end. Then the eye has moved: the front carbon is near the back one, which is drawn as a circle. "
            "Last the two are on one axis: a dot in a circle.")
def sawhorse_to_circle(c):
    page(c, FULL, 1.5, low=0.8)
    y = 3.1
    # 1: a slanted view; the front carbon is at the lower left
    front, back = np.array([1.65, y - 0.45]), np.array([3.1, y + 0.4])
    c.segment(front, back, width=1.0)
    spokes(c, back, ("CH3", "H", "H"), ANGLE, 0.95)
    spokes(c, front, ("CH3", "H", "H"), 0, 0.95)
    # 2: the eye is nearly on the axis
    back, front = np.array([7.05, y + 0.1]), np.array([6.72, y - 0.08])
    c.circle(back, 0.5, color="ink", fill="white", width=1.0)
    spokes(c, back, ("CH3", "H", "H"), ANGLE, 1.12, inner=0.5)
    c.circle(back, 0.5, color="ink", fill="white", width=1.0)
    c.segment(front, back, width=1.0)
    spokes(c, front, ("CH3", "H", "H"), 0, 1.12)
    c.circle(front, 0.05, n=16, fill="ink")
    # 3: Newman
    molecules.newman(c, molecules.structure("structures/butane.yaml"), (2, 3), (1, 4), ANGLE, at=(11.4, y), r=0.5)
    for x in (4.75, 8.9):
        c.arrow((x, y), (x + 0.65, y), color="muted")
    for x, words in ((2.4, "from the side"), (6.9, "nearly along the bond"), (11.4, "along the bond")):
        c.text((x, 1.15), words, color="mutedtext")
