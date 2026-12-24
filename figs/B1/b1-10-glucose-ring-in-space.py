"""B1, Chapter 10, fig:swe-ring-space. The two rings of glucose as models, seen a little from above. The moving figure is interactive/glucose-ring-in-space."""

import math

import numpy as np
from _b1 import page
from _b1_10 import ALPHA, BETA, CENTRE, GREY, heading, ring_in_space, ruler, say
from chb.figlib import FULL, elements, figure

H, S = 2.65, 0.82                                          # S: cm for each Å, 82 million times larger
TURN, TILT = math.radians(-45), math.radians(14)            # turned about the upright line, and then tilted towards the reader
SIZE = {"C": 0.15, "O": 0.19, "H": 0.1}


def model(c, form, o, colour):
    """The model. Gives the places of the atoms on the page."""
    names, places = zip(*ring_in_space(form), strict=True)
    p = np.array(places)
    x = p[:, 0] * math.cos(TURN) + p[:, 2] * math.sin(TURN)
    z = -p[:, 0] * math.sin(TURN) + p[:, 2] * math.cos(TURN)
    y, z = p[:, 1] * math.cos(TILT) - z * math.sin(TILT), p[:, 1] * math.sin(TILT) + z * math.cos(TILT)
    q = np.column_stack([o[0] + S * x, o[1] + S * y])
    paint = []
    for i, a in enumerate(names):
        for j in range(i):
            reach = 1.2 if "H" in (a, names[j]) else 1.75
            if np.linalg.norm(p[i] - p[j]) < reach and (a, names[j]) != ("H", "H"):
                ink = GREY if "H" in (a, names[j]) else colour if {a, names[j]} == {"C1", "O1"} else "#374151"
                paint.append(((z[i] + z[j]) / 2, q[i], q[j], ink, 1.1 if "H" in (a, names[j]) else 2.6))
        fill = "white" if a == "H" else "#374151" if a[0] == "C" else elements.colour("O")
        paint.append((z[i] + 0.35, q[i], None, CENTRE if a == "C1" else fill, SIZE[a[0]]))
    for _, a, b, ink, w in sorted(paint, key=lambda e: e[0]):
        if b is None:
            c.circle(a, w, color=GREY if ink == "white" else "white", width=0.6, fill=ink)
        else:
            c.segment(a, b, color="white", width=w + 1.6)
            c.segment(a, b, color=ink, width=w)
    return dict(zip(names, q, strict=True))


@figure("b1-10-glucose-ring-in-space", size=(FULL, H), kind="molecule-3d",
        alt="Two models of a glucose ring with balls and sticks, seen from the side and a little from above. Carbon 1 is green and stands in front on the right. On the left, beta: all OH groups and the CH2OH group point away to the sides, and only small hydrogen atoms stand up or down. On the right, alpha: the same ring, but the OH group of carbon 1 points straight down, and an arrow marks it.")
def f(c):
    page(c, FULL, H)
    model(c, "beta", (3.35, 3.55), BETA)
    at = model(c, "alpha", (10.0, 3.55), ALPHA)
    heading(c, 3.35, 6.3, r"$\beta$ form", BETA)
    heading(c, 10.0, 6.3, r"$\alpha$ form", ALPHA)
    o = at["O1"]
    c.path([o + (-0.95, -0.75), o + (-0.24, -0.2)], color=ALPHA, width=1.4, arrow="->")
    say(c, o[0] - 1.05, o[1] - 0.8, "down", ALPHA, "left")
    say(c, 0.2, 0.35, "82 million times larger", GREY, "right")
    ruler(c, 5.9, 0.35, S, 2, "2 Å")
    c.circle((11.6, 0.35), 0.13, color="white", width=0.5, fill=CENTRE)
    say(c, 11.85, 0.35, "carbon 1", CENTRE, "right")
