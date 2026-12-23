"""S14, Chapter 4, fig:shr-four-equal-bonds. The ammonium ion as a model and as a drawing: four bonds of one kind."""

import numpy as np
from _s14_04 import AMMONIUM, draw, page, words
from chb.figlib import WIDE, elements, figure, models

COLOURS = "real"
# the directions of a regular tetrahedron; the length is not measured, so the model has no scale
CORNERS = [np.array(p, float) for p in ((1, 1, 1), (-1, 1, -1), (1, -1, -1), (-1, -1, 1))]


@figure("s14-04-four-equal-bonds", size=(WIDE, 1.55), kind="drawing",
        alt="Left, a model of balls and sticks: one nitrogen ball with four equal sticks to four hydrogen balls. Right, the drawing "
            "with N in the middle and four lines of one colour to four H, in brackets with a plus.")
def equal(c):
    page(c, WIDE, 1.55)
    at = np.array([2.8, 2.2])
    seen = sorted((models.view(p, 12, 18) for p in CORNERS), key=lambda q: q[2])
    for front in (False, True):
        if front:
            elements.atom(c, at, "N", 0.36)
        for q in seen:
            if (q[2] > 0) == front:
                p, v = at + 0.8 * q[:2], q[:2] / np.hypot(*q[:2])
                c.segment(at + (0.3 if front else 0) * v, p - 0.2 * v, color="ink", width=2.2)
                elements.atom(c, p, "H", 0.25)
    draw(c, AMMONIUM, (7.8, 2.2), brackets=True)
    words(c, (2.8, 0.35), "model", colour="muted", size="footnotesize")
    words(c, (7.8, 0.35), "Lewis structure", colour="muted", size="footnotesize")
