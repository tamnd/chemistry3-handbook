"""S14, Chapter 6, fig:shp-summary-count-groups. From a formula to its poles in six steps, with water."""

import numpy as np
from _s14 import page
from _s14_06 import ANGLE, bent, flat, ringed, shape

from chb.figlib import FULL, figure, tint

STEPS = (("1", "draw", "8 electrons, 4 pairs"), ("2", "count", "2 bonds + 2 pairs = 4"), ("3", "part", "4 groups in space"), ("4", "name", "only the atoms: bent"),
         ("5", "angle", "a little less than 109.5°"), ("6", "poles", "1.85 D"))


@figure("s14-06-summary-count-groups", size=(FULL, 3.3), kind="molecule-3d",
        alt="Six boxes with water. 1, draw: the Lewis structure. 2, count: a ring round O, two bonds and two lone pairs make four groups. 3, part: "
            "four groups in space with two orange drops. 4, name: only the atoms, bent. 5, angle: 104.5 degrees, a little less than 109.5. 6, "
            "poles: two bond arrows and their sum, 1.85 D.")
def steps(c):
    page(c, FULL, 3.3)
    places = []
    for k, (n, word, more) in enumerate(STEPS):
        x, y = 0.1 + 4.5 * (k % 3), 4.35 - 4.2 * (k // 3)
        c.rounded_rect(x, y, x + 4.2, y + 3.85, 0.12, color="muted", width=0.9, fill=tint("#0F6868", 0.96))
        c.circle((x + 0.4, y + 3.42), 0.24, fill="#0F6868", color=None)
        c.text((x + 0.4, y + 3.42), n, color="white", gap=0, size="small")
        c.text((x + 0.8, y + 3.42), word, pos="right", gap=0)
        c.text((x + 2.1, y + 0.35), more, size="footnotesize")
        places.append(np.array([x + 2.1, y + 2.0]))
    for k in (0, 1, 3, 4):
        c.arrow(places[k] + (2.12, 0), places[k] + (2.38, 0), width=1.4)
    way = bent(ANGLE["H2O"])
    for k in (0, 1):
        flat(c, places[k], [("O", 0, 0), ("H", -1, 0), ("H", 1, 0)], [(0, 1, 1), (0, 2, 1)], [(0, 90), (0, -90)], bond=1.15)
    ringed(c, places[1], 0.5)
    s = {"centre": "O", "ends": "H", "scale": 0.9, "bond": 1.3, "places": way}
    shape(c, 4, 2, turn=32, tilt=8, at=places[2] + (0, 0.05), **s)
    shape(c, 4, 2, turn=0, tilt=0, at=places[3] + (0, 0.35), hide=True, **s)
    shape(c, 4, 2, turn=0, tilt=0, at=places[4] + (0, 0.35), hide=True, marks=[(1, 2, r"104.5^\circ", 0.7)], **s)
    whole = np.linalg.norm(way[0] + way[1])
    shape(c, 4, 2, turn=0, tilt=0, at=places[5] + (0, 0.45), hide=True, arrows=[1, 1], total=(places[5] + (0, 0.0), 0.55 * 1.85 / whole), gap=0.42, **s)
