"""F4, Chapter 11, fig:han-overlay. A clay model, its mirror image, and the two laid over each other: two balls never fit."""

import numpy as np
from _f4_06 import CLAY, TETRAHEDRON, balls
from _f4_11 import note, order, page, turns

from chb.figlib import FULL, figure, models

COLOURS = "real"
FILL = {"white": "#FFFFFF", "black": "#3A3D42", "blue": "#2F6BD0", "red": "#C8403B"}
TURN, TILT = 45.0, 25.0


@figure("f4-11-does-it-match", size=(FULL, 1.95), aspect="auto", kind="molecule-3d",
        alt="Left: a clay model with black above, white at the left, blue at the right and red behind. Middle: its mirror image, in "
            "which blue and red have changed places. Right: the second model lies over the first. Black and white fit, and a small red "
            "ball lies on the blue one and a small blue ball on the red one.")
def does_it_match(c):
    page(c, FULL, 1.95)
    t = TETRAHEDRON
    one = {"CH3": t["up"], "H": t["left"], "NH2": t["right"], "COOH": t["back"]}
    two = {**one, "NH2": one["COOH"], "COOH": one["NH2"]}
    ranks = order(tuple(one))
    assert turns([one[k] for k in ranks]) == "S" and turns([two[k] for k in ranks]) == "R"
    # the second is the mirror image: every distance between two balls is the same, and the hand is the other one
    for a in one:
        for b in one:
            assert a == b or abs(np.dot(one[a], one[b]) + 1 / 3) < 1e-2 and abs(np.dot(two[a], two[b]) + 1 / 3) < 1e-2
    s, y = 1.2, 2.55
    for x, m, words in ((2.0, one, "a model"), (6.6, two, "its mirror image"), (11.3, one, "one laid over the other")):
        balls(c, (x, y), m, scale=s, turn=TURN, tilt=TILT, r=0.4, core=0.3, names=x < 11)
        note(c, (x, 0.35), words)
    for k, v in two.items():
        q = models.view(np.asarray(v, float), TURN, TILT)
        c.circle(np.array([11.3, y]) + s * q[:2], 0.2, n=40, fill=FILL[CLAY[k]], color="white" if CLAY[k] != "white" else "ink", width=1.0)
