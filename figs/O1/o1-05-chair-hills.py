"""O1, Chapter 5, fig:trn-chair-hills. The energy of cyclohexane on the way from one chair to the other, with the ring at each stop."""

import math

import numpy as np
from _o1_05r import CENTRE, COLD, DEAR, SHAPE, flat, page, ph, ring, words

from chb.figlib import FULL, figure

H = 2.9
HC, TW, BT = SHAPE["half-chair"], SHAPE["twist"], SHAPE["boat"]
STOPS = (("chair", 0.0, 0, 30), ("half-chair", HC, 51, 30), ("twist", TW, 90, 30), ("boat", BT, 90, 60), ("twist", TW, 90, 90),
         ("half-chair", HC, 129, 90), ("chair", 0.0, 180, 90))
assert (HC, TW, BT) == (43.0, 21.0, 25.0)


def way(x):
    k = min(int(x), 5)
    a, b = STOPS[k][1], STOPS[k + 1][1]
    return a + (b - a) * (1 - math.cos(math.pi * (x - k))) / 2


@figure("o1-05-chair-hills", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="The energy of cyclohexane along the way of a flip. The chair at 0, the half-chair at 43 kilojoules per mole, a twist form at 21, the "
            "boat at 25, another twist form at 21, a second half-chair at 43 and the other chair at 0. The ring is drawn at each stop.")
def chair_hills(c):
    page(c, FULL, H)
    f = ph.Frame(c, (-0.45, 6.45), (0, 50), box=(1.0, 0.95, 13.2, 6.0))
    f.axes("", "", xticks=[], yticks=(0, 10, 20, 30, 40), over=0.0)
    c.label(f(-0.45, 50), r"E\,/\,(\mathrm{kJ/mol})", pos="above", gap=5)
    xs = np.linspace(0, 6, 241)
    f.curve((xs, [way(x) for x in xs]), color=COLD)
    for k, (name, e, theta, phi) in enumerate(STOPS):
        c.point(f(k, e), color=DEAR if name == "half-chair" else CENTRE, r=3)
        r = ring(theta, phi)
        p = flat(r, 20, 16, 0.42)
        y = f(k, e)[1] + {"twist": -0.7, "chair": 1.1}.get(name, 0.65)
        at = np.array([f(k, 0)[0], y])
        c.path([at + q for q in p], closed=True, color="ink", width=1.1)
        words(c, at[0], 0.5, name)
