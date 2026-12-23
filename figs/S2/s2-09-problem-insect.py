"""S2, Chapter 9, fig:drp-problem-insect. A pond cut open: a stone at the bottom, a small boat of wood, a water strider."""

import numpy as np
from _s2 import CM, INK, Art, box, page, spline
from _s2_09 import FLAT, POND, POND_LINE, strider, surface

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-09-problem-insect", size=(FULL, 2.4), kind="drawing",
        alt="A pond from the side, cut open. A grey stone lies at the bottom. A small boat of wood is on the water, and its lower part is in the water. An insect with long legs stands on "
            "the water with its feet in small dents.")
def problem_insect(c):
    page(c, FULL, 2.4)
    a, top = Art(c), 3.45
    a.shape(box(0.05, 0.05, 13.41, CM * 2.4 - 0.05, 0.3), "#E4F3FA", "#C9B99C", 1.0)
    at, s = (10.3, top - 0.12), 0.95
    boat = Art(c, (5.9, top), 1.0)
    boat.shape(np.array([(-1.5, 0.35), (1.7, 0.35), (1.15, -0.5), (-1.15, -0.5)]), "#D79A5B", INK, 1.5)
    boat.stroke([(-0.1, 0.35), (-0.1, 1.9)], "#7A4B22", 4.0, soft=False)
    boat.shape(np.array([(0.02, 1.85), (0.02, 0.6), (1.15, 0.6)]), "#FFFFFF", INK, 1.3)
    line = surface(0.08, 13.38, [at[0] + s * f[2][0] for f in FLAT], 0.13, 0.2) + np.array([0, top])
    a.shape([*line, (13.38, 0.4), (0.08, 0.4)], POND, None, opacity=0.72)
    a.stroke(line, POND_LINE, 2.4, soft=False)
    a.shape([(0.08, 0.75), (4.0, 0.55), (9.0, 0.7), (13.38, 0.6), (13.38, 0.35), (13.32, 0.2), (13.23, 0.12), (13.1, 0.07), (0.36, 0.07), (0.22, 0.12), (0.13, 0.2), (0.08, 0.35)], "#C9A46A", "#8A6A3A", 1.2)
    a.shape(spline([(1.6, 0.6), (1.45, 1.1), (1.95, 1.65), (2.8, 1.7), (3.45, 1.25), (3.5, 0.65), (2.5, 0.5)]), "#8E959E", INK, 1.5)
    a.stroke([(1.95, 1.25), (2.35, 1.45)], "#C9CED4", 3.0)
    strider(Art(c, at, s), FLAT, dents=False)
