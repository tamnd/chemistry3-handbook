"""O1, Chapter 5, fig:trn-five-frames. Methylcyclohexane in five frames of a flip. One bond of the ring is marked."""

import numpy as np
from _o1_05r import DEAR, OUTWARD, UPRIGHT, flat, methyl_ring, page, ring, twist, words

from chb.figlib import FULL, figure

H = 1.95
MARK = 2                                    # the marked bond runs from corner 2 to corner 3
FRAMES = ((0, "upright"), (51, ""), (90, ""), (129, ""), (180, "outward"))
TURNS = [round(twist(ring(t), MARK)) for t, _ in FRAMES]
assert abs(TURNS[0]) in (59, 60) and TURNS[0] * TURNS[-1] < 0


@figure("o1-05-flip-in-five-frames", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five drawings of a ring of six carbon atoms with a methyl group: a chair with the group upright, a half-chair, a twist form, a "
            "second half-chair, and the other chair with the group outward. The turn angle of one marked bond goes from minus 60 to plus 60 degrees.")
def five_frames(c):
    page(c, FULL, H)
    for k, (theta, where) in enumerate(FRAMES):
        x = 1.4 + 2.66 * k
        at, _, _, m = methyl_ring(theta)
        p = flat(at, 20, 16, 0.56, (x, 2.75))
        c.path(p[:6], closed=True, color="ink", width=1.2)
        c.segment(p[MARK], p[MARK + 1], color=DEAR, width=2.6)
        u = (p[m] - p[0]) / np.linalg.norm(p[m] - p[0])
        ink = {"upright": UPRIGHT, "outward": OUTWARD, "": "ink"}[where]
        c.segment(p[0], p[m], color=ink, width=1.3)
        c.text(p[m] + 0.36 * u, r"CH\textsubscript{3}", color=ink)
        words(c, x, 1.25, ("chair", "half-chair", "twist", "half-chair", "chair")[k])
        words(c, x, 0.45, rf"${round(TURNS[k], -1) + 0:+d}^\circ$".replace("+0", "0"), color=DEAR)
