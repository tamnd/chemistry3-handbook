"""F4, Chapter 6, fig:dep-clay-pair. Two clay models with the same four colours, and their equal shadows."""

import numpy as np
from _f4_06 import balls, page

from chb.figlib import WIDE, figure, tint

COLOURS = "real"
S = 1.25
LEFT = {"CH3": (0.0, 1.0, 0.0), "H": (-0.816, -0.333, 0.471), "NH2": (0.816, -0.333, 0.471), "COOH": (0.0, -0.333, -0.943)}
RIGHT = {k: (v[0], v[1], -v[2]) for k, v in LEFT.items()}


@figure("f4-06-clay-pair", size=(WIDE, 2.9), aspect="auto", kind="drawing",
        alt="Two clay models. Each has a grey ball in the middle and a black ball on top, a white ball at the left, a blue ball "
            "at the right and a red ball. In the first model the red ball is behind, in the second it is in front. The shadows "
            "of the two models on the wall are equal.")
def clay_pair(c):
    page(c, WIDE, 2.9)
    for x, places, words in ((2.8, LEFT, "red ball behind"), (7.9, RIGHT, "red ball in front")):
        balls(c, (x, 5.15), places, scale=S)
        c.text((x, 3.5), words)
        o = np.array([x, 1.55])
        for v in places.values():
            p = o + 0.8 * np.array(v[:2])
            c.segment(o, p, color="#3A3D42", width=1.4)
            c.circle(p, 0.24, n=36, fill="#3A3D42", color=None)
        c.circle(o, 0.24, n=36, fill="#3A3D42", color=None)
    c.path([(0.4, 0.6), (10.4, 0.6), (10.4, 2.85), (0.4, 2.85)], color=None, closed=True, fill=tint("#E8D9A0", 0.55), layer=0)
    c.text((5.35, 1.0), "the wall", color="mutedtext")
