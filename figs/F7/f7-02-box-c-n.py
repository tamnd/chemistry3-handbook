"""F7, Chapter 2, fig:knd-c-n. Hydrogen peroxide with its half-turn axis, and the same molecule along the O-O bond."""

import math

from _f7 import TURN, mark, page
from _f7_02 import read, show

from chb.figlib import FULL, elements, figure


@figure("f7-02-box-c-n", size=(FULL, 2.3), kind="molecule-3d",
        alt="Left: hydrogen peroxide with an upright blue axis through the middle of the O-O bond, with the filled lens of order 2. A bent arrow leads around it. Right: the molecule along the O-O bond. The front hydrogen atom points up to the right, the back one up to the left, and the axis runs upright between them. The angle between the two bonds is about 112 degrees.")
def two(c):
    page(c, FULL, 2.3)
    model = read("hydrogen-peroxide")
    show(c, model, (24, 16, 1.35, (3.5, 2.75)), [("a", (0, 1, 0), 2, 1.45)])
    c.path([(3.5 + 0.55 * math.cos(math.radians(a)), 4.45 + 0.13 * math.sin(math.radians(a))) for a in range(-230, -19, 7)], color=TURN, width=1.3, arrow="->")
    c.segment((6.73, 0.2), (6.73, 5.6), color="light", width=0.7)
    # along the bond: the two O-H bonds as they lie in the plane across it
    xyz, at, scale = model[1], (10.0, 1.95), 2.0
    o, h = [xyz[i] for i in (0, 1)], [xyz[i] for i in (2, 3)]
    front = 0 if o[0][0] > o[1][0] else 1
    ends = [((h[i] - o[i])[2] * -1, (h[i] - o[i])[1]) for i in (front, 1 - front)]
    angle = [math.degrees(math.atan2(y, x)) for x, y in ends]
    assert abs(sum(angle) - 180) < 1, angle                                       # the axis stands upright halfway between them
    c.segment((at[0], at[1] - 0.95), (at[0], at[1] + 2.7), color=TURN, width=1.3)
    mark(c, (at[0], at[1] + 2.9), 2)
    for k, (x, y) in enumerate(ends[::-1]):
        p = (at[0] + scale * x, at[1] + scale * y)
        c.segment(at, p, color="ink" if k else "muted", width=2.0 if k else 1.2)
        if not k:
            c.circle(at, 0.62, color="muted", fill="white", width=1.2)
        elements.atom(c, p, "H", 0.34 if k else 0.27)
    elements.atom(c, at, "O", 0.42)
    c.text((at[0] + scale * ends[0][0], at[1] + scale * ends[0][1] - 0.62), "front", size="footnotesize")
    c.text((at[0] + scale * ends[1][0], at[1] + scale * ends[1][1] - 0.62), "back", size="footnotesize")
    c.text((3.5, 0.35), "from the side", size="footnotesize")
    c.text((at[0], 0.35), "along the bond", size="footnotesize")
