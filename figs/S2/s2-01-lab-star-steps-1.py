"""S2, Chapter 1, fig:pud-lab-star-steps-1. Steps 1 to 3 of the lab: the tray and the cup, the first star, the second star."""

import math

from _s2 import _s1, INK, PEOPLE, WATER, Art, oval, page, person, star, strip, tray, tube

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-lab-star-steps-1", size=(FULL, 3.1), kind="drawing",
        alt="Three pictures at a table. One: the grandfather sets a dark blue tray and a small cup of water on the table. Two: Mai paints a small star of "
            "water on the tray with one wet finger. Three: she finishes a second star beside the first.")
def lab_star_steps_1(c):
    page(c, FULL, 3.1)
    def behind(k, b):
        who = ("grandfather", "mai", "mai")[k]
        hold.append(person(c, who, (b[0] + 2.1, b[1] + (1.05 if k == 0 else 1.45)), 0.64, left=None, right=None, look=(0, -1.0), legs=False))


    def cup(p):
        a = Art(c, p)
        a.shape([(-0.36, 0.0), (0.36, 0.0), (0.46, 0.95), (-0.46, 0.95)], "#F6D465", INK, 1.3)
        a.shape(oval((0, 0.95), 0.46, 0.14), WATER, INK, 1.2)


    def arm(k, who, side, p, finger=None):
        a = hold[k]
        q = ((p[0] - a.at[0]) / a.s, (p[1] - a.at[1]) / a.s)
        d = math.hypot(q[0] - 0.72 * side, q[1] - 3.62)
        if d > 2.3:                                             # as far as the arm can reach
            q = (0.72 * side + (q[0] - 0.72 * side) * 2.3 / d, 3.62 + (q[1] - 3.62) * 2.3 / d)
        if finger:
            f = ((finger[0] - a.at[0]) / a.s, (finger[1] - a.at[1]) / a.s)
            a.shape(tube([q, f], 0.27, 0.22), PEOPLE[who]["skin"], INK, 1.1)
        _s1._arm(a, who, (0.72 * side, 3.62), q, side)


    hold = []
    boxes = strip(c, 3, FULL, 3.1, top=3.4, behind=behind)
    for k, b in enumerate(boxes):
        tray(Art(c, (b[0] + (1.55 if k == 0 else 2.12), b[1] + 1.35)), 1.35 if k == 0 else 1.9, 0.8 if k == 0 else 1.05)
    x, y = boxes[0][0], boxes[0][1]
    cup((x + 3.6, y + 0.95))
    arm(0, "grandfather", -1, (x + 0.65, y + 2.1))
    arm(0, "grandfather", 1, (x + 3.2, y + 1.55))
    x, y = boxes[1][0], boxes[1][1]
    star(Art(c, (x + 1.25, y + 1.3), 0.7))
    arm(1, "mai", -1, (x + 1.42, y + 2.1), (x + 1.27, y + 1.74))
    x, y = boxes[2][0], boxes[2][1]
    star(Art(c, (x + 1.25, y + 1.3), 0.7))
    star(Art(c, (x + 2.98, y + 1.3), 0.7))
    arm(2, "mai", 1, (x + 2.84, y + 2.1), (x + 2.97, y + 1.74))
