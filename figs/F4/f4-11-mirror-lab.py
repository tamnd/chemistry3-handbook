"""F4, Chapter 11, fig:han-mirror-lab. The home lab: the template with the four slips, the model on it, and the model at a mirror."""

import math

import numpy as np
from _f4_06 import CLAY, TETRAHEDRON, balls
from _f4_11 import card, note, order, page, tint, turns, unit

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
REACH = 6.0                                         # cm from the middle of the grey ball to the middle of each other ball
SIDE = REACH * math.sqrt(8 / 3)
assert round(SIDE, 1) == 9.8 and abs(REACH / 3 - 2.0) < 1e-9
AT = {"NH2": "up", "COOH": "left", "CH3": "right", "H": "back"}


def hand(places):
    return turns([unit(np.asarray(places[g], float)) for g in order(tuple(places))])


@figure("f4-11-mirror-lab", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Left: a sheet of paper with a triangle whose three sides are 9.8 cm long. A slip with the name of a colour lies on each corner and in "
            "the middle. Right: a model that stands on three balls before a mirror, and its mirror image with the red ball on the other side.")
def mirror_lab(c):
    page(c, FULL, 2.7)
    s, o = 0.31, np.array([2.75, 3.15])
    c.path([(0.3, 0.95), (5.2, 0.95), (5.2, 6.5), (0.3, 6.5)], closed=True, fill="white", color="muted", width=0.7)
    r = SIDE * s / math.sqrt(3)
    tri = [o + r * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for a in (90, 210, 330)]
    assert all(abs(np.linalg.norm(tri[i] - tri[i - 1]) / s - SIDE) < 1e-6 for i in range(3))
    c.path(tri, closed=True, color="ink", width=1.0)
    ph.dimension(c, tuple(tri[1] - (0, 0.75)), tuple(tri[2] - (0, 0.75)), color="accent", ext=False)
    note(c, (o[0], tri[1][1] - 1.07), "9.8 cm", "accent")
    for p, name in zip([*tri, o], ("COOH", "CH3", "H", "NH2")):
        card(c, p[0] - 0.5, p[1] - 0.26, p[0] + 0.5, p[1] + 0.26, fill=tint("accent", 0.9), color="muted")
        note(c, p, CLAY[name], "ink")
    note(c, (2.75, 0.4), "template and four slips")
    # the model and its image: the plane of the mirror stands across the page
    model = {g: TETRAHEDRON[p] for g, p in AT.items()}
    image = {g: (-x, y, z) for g, (x, y, z) in model.items()}
    assert {hand(model), hand(image)} == {"R", "S"}
    lying = {g: ((p - o)[0], -r / 3, -(p - o)[1]) for g, p in zip(("COOH", "CH3", "H"), tri)}      # the far side of the paper is up on the page
    assert hand(lying | {"NH2": (0.0, 1.0, 0.0)}) == hand(model)                                  # the slips give this model
    m = 9.55
    c.path([(m - 0.09, 1.0), (m + 0.09, 1.0), (m + 0.09, 6.4), (m - 0.09, 6.4)], closed=True, fill=tint("accent", 0.7), color="muted", width=0.6)
    for x, who, turn in ((m - 2.05, model, 44), (m + 2.05, image, -44)):
        balls(c, (x, 3.4), who, scale=1.6, r=0.45, core=0.36, turn=turn, tilt=20)
    note(c, (m - 2.05, 0.4), "model")
    note(c, (m, 0.4), "mirror")
    note(c, (m + 2.05, 0.4), "image")
