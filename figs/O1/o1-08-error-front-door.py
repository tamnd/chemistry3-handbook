"""O1, Chapter 8, fig:sub-front-door. The partner from the front and from behind, and what each drawing says about the clock of the hand."""

import math

import numpy as np
from _o1 import bent, cross, hook
from _o1_08 import HAND, IN, OUT, TURNED, page, tint, way, words
from _o1_08_hands import centre, pair

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("o1-08-error-front-door", size=(FULL, 3.1), kind="drawing",
        alt="Two rows. Above, with a cross: the new iodide ion comes from the right, beside the iodine atom that leaves. In the product the new iodine is on the right again and the three "
            "other groups did not move, so the hand is the same, and a small graph of the angle against time is level. Below, with a hook: the new iodide ion comes from the left, on "
            "the side away from the iodine atom. In the product the new iodine is on the left, the three other groups have folded over, and the graph of the angle falls.")
def front_door(c):
    page(c, FULL, 3.1)
    for y, right in ((5.9, False), (2.0, True)):
        (hook if right else cross)(c, 0.35, y + 1.3)
        o, end, away = centre(c, 3.0, y, goes="I", front="C_6H_{13}")
        if right:
            n = away + [-0.45, 0]
            words(c, *n, r"$\mathrm{I^-}$", IN)
            pair(c, n[0] + 0.3, n[1])
            bent(c, n + [0.36, 0.05], o + [-0.17, 0.05], rise=0.22, colour=IN)
        else:
            n = np.array([4.75, y + 1.15])
            words(c, *n, r"$\mathrm{I^-}$", IN)
            pair(c, n[0] - 0.32, n[1])
            bent(c, n + [-0.4, 0], o + [0.12, 0.16], rise=-0.15, colour=IN)
        bent(c, (o + end) / 2 + [0.1, -0.06], end + [0.25, -0.25], rise=-0.35, colour=OUT)
        way(c, 5.0, y, 0.8)
        centre(c, 8.0 if right else 7.3, y, side=-1 if right else 1, goes="I", colour=IN, front="C_6H_{13}")
        words(c, 7.65, y + 1.5, "turned" if right else "the same hand", TURNED if right else HAND)
        f = ph.Frame(c, (0, 1), (0, 1), box=(10.3, y - 0.75, 12.9, y + 0.8))
        c.path([(10.3, y + 1.0), (10.3, y - 0.75), (13.1, y - 0.75)], color="ink", width=0.8)
        t = np.linspace(0, 1, 40)
        c.path([f(v, 0.85 * (math.exp(-3 * v) if right else 1)) for v in t], color=IN, width=1.4)
        words(c, 10.2, y + 1.3, "angle", "mutedtext", "right")
        words(c, 11.7, y - 1.1, "time", "mutedtext")
        words(c, 11.95, y + 0.8 if right else y - 0.1, "the clock runs" if right else "it stands still", "ink")
    c.segment((0.2, 3.95), (13.2, 3.95), color=tint("ink", 0.7), width=0.6)
