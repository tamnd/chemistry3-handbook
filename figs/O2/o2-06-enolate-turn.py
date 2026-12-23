"""O2, Chapter 6, fig:alp-enolate-turn. The enolate of ethanal in space, with its charge and with its highest filled cloud.
interactive/enolate-turn turns it."""

import numpy as np
from _o2 import CENTRE, OUT, POOR, RICH, page, tint
from _o2_01 import say
from _o2_06 import EXTRA, FLAT, SHELF

from chb import molecule as mo
from chb.figlib import FULL, figure, models

H = 2.5
ION = mo.molecule({"id": "enolate", "name": "enolate of ethanal", "smiles": "C=C[O-]", "charge": -1, "space": {"source": "by hand, see _o2_06", "xyz": FLAT}})
ORDER = ("alpha", "C", "O")
SIGN = {"alpha": 1, "C": 1, "O": -1}


@figure("o2-06-enolate-turn", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="The flat enolate of ethanal two times, seen from a little above. Left, a pale skin round each heavy atom for the extra charge: large and red at oxygen, small and blue at carbon, middle and red at the alpha carbon. "
            "Right, the highest filled cloud: a ball above and one below each atom. The balls at the alpha carbon are the largest, those at oxygen are smaller, and those in the middle are small.")
def ion(c):
    page(c, FULL, H)
    turn, tilt, scale = 0, 24, 1.05
    for x, cloud in ((3.4, False), (10.1, True)):
        at = np.array([x + 0.3, 3.4])
        more = []
        for n, p in zip(ORDER, FLAT, strict=False):
            p = np.array(p, float)
            if cloud:
                r = 1.35 * SHELF[n] ** 0.5
                for side in (1, -1):
                    q = models.view(p + np.array([0, side * (r + 0.12), 0]), turn, tilt)
                    colour = CENTRE if side * SIGN[n] > 0 else OUT
                    more.append((q[2], lambda q=q, r=r, colour=colour: c.circle(at + scale * q[:2], scale * r, n=48, fill=tint(colour, 0.55), color=colour, width=0.8, opacity=0.6)))
            else:
                q, r = models.view(p, turn, tilt), 0.36 + 0.75 * abs(EXTRA[n]) ** 0.5
                colour = RICH if EXTRA[n] < 0 else POOR
                more.append((q[2] - 2, lambda q=q, r=r, colour=colour: c.circle(at + scale * q[:2], scale * r, n=48, fill=tint(colour, 0.7), color=colour, width=0.8)))
        models.molecule(c, ION, turn, tilt, scale, at, xyz=FLAT, more=more)
        o, a = (at + scale * models.view(np.array(FLAT[k], float), turn, tilt)[:2] for k in (2, 0))
        if not cloud:
            say(c, o[0] + 1.15, o[1] + 0.35, "−0.79", RICH, "right")
            say(c, a[0] - 0.85, a[1] - 0.45, "−0.30", RICH, "left")
            m = at + scale * models.view(np.array(FLAT[1], float), turn, tilt)[:2]
            say(c, m[0], m[1] + 0.95, "+0.09", POOR)
        say(c, x, 0.35, "highest filled cloud" if cloud else "extra charge")
