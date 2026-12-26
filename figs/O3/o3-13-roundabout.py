"""O3, Chapter 13: roundabout."""

import math

from _o3_13 import IN, OUT, atom, frame, group, page, words
from chb.figlib import FULL, figure


@figure("o3-13-roundabout", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Five frames. A chloride ion comes to the molecule from the left. The CH3 group goes round the heavy iodine atom: in the "
            "second frame it is below it, in the third at the right, in the fourth above it. In the last frame it is back at the "
            "left, chloride is bound at the carbon atom, and iodide leaves slowly.")
def roundabout(c):
    page(c, FULL, 1.95)
    for k, (a, cl) in enumerate(((0, 1), (90, 1), (180, 1), (300, 1), (360, 0))):
        x = 1.35 + 2.7 * k
        frame(c, x - 1.28, 0.75, x + 1.28, 4.4, width=0.6)
        if k < 4:                                                  # the heavy iodine stays, and the CH3 group goes round it
            ix, t = x + (0.55 if k == 0 else 0.2), math.radians(a)
            group(c, ix - 0.61 * math.cos(t), 2.6 - 0.61 * math.sin(t), angle=a, umbrella=1, iodine=0.9, k=0.68)
            atom(c, "Cl", x - (0.95, 0.85, 0.9, 0.85)[k], 2.6 - (0, 0.35, 0.75, 0.85)[k], 0.68)
        else:
            group(c, x - 0.3, 2.6, umbrella=-1, iodine=1.5, chlorine=0.82, k=0.68)
        words(c, x, 0.35, str(k + 1) + ": " + ("start", "90°", "180°", "300°", "360°")[k], "mutedtext")
        if 0 < k < 4:
            pts = [(x + 0.2 + 0.78 * math.cos(math.radians(a + v)), 2.6 + 0.78 * math.sin(math.radians(a + v))) for v in range(230, 291, 5)]
            c.path(pts, color="#0F6868", width=1.2)
            c.arrow(pts[-3], pts[-1], color="#0F6868", width=1.2)
    c.arrow((0.3, 1.45), (1.2, 1.45), color=IN, width=1.4)
    c.arrow((12.3, 1.45), (12.8, 1.45), color=OUT, width=1.4)
