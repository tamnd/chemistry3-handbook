"""S2, Chapter 9, fig:drp-lab-drops-steps-1. The lab: the grown-up draws the circles, and the child lets the first drop fall."""

from _s2 import _s1, INK, Art, number, page, person, strip, tube
from _s2_09 import arm, ball, pipette, ring, sheet

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-09-lab-drops-steps-1", size=(FULL, 2.9), kind="story",
        alt="Two pictures. One: Grandfather sits at a table and draws the last of three circles on a sheet of baking paper with a pencil. Two: Mai sits at the table and holds a pipette of "
            "clear plastic, longer than her hand, over the first circle. One round drop falls. A plastic cup with a little water stands beside the sheet.")
def lab_drops_steps_1(c):
    page(c, FULL, 2.9)
    for k, b in enumerate(strip(c, 2, FULL, 2.9)):
        x, y = b[0], b[1]
        who = ("grandfather", "mai")[k]
        g = person(c, who, (x + (2.0, 4.6)[k], y - 0.45), (0.66, 0.78)[k], left=None, right=None, look=((0.7, -1.0), (-0.9, -0.8))[k], legs=False)
        _s1.ground(c, x, y, b[2], b[3], floor=y + 2.55, wall=None, under=_s1.TABLE)
        s = Art(c, (x + 3.9, y + 0.4))
        sheet(s, 4.7, 1.65)
        for u in (-1.3, 0.0, 1.3):
            ring(s.sub((u, 0.8)), 1.1, 0.45, 2.0)
        to = (lambda p, g=g: ((p[0] - g.at[0]) / g.s, (p[1] - g.at[1]) / g.s))
        z = Art(c)
        if k == 0:
            tip, q = (x + 5.65, y + 1.12), (x + 5.2, y + 2.4)
            z.shape(tube([tip, (tip[0] - 0.62, tip[1] + 1.78)], 0.17, 0.17), "#F2B63C", INK, 1.1)
            z.shape([(tip[0] - 0.13, tip[1] + 0.12), (tip[0] + 0.05, tip[1] + 0.19), (tip[0] + 0.05, tip[1] - 0.08)], "#4A4F58", INK, 0.8)
            arm(g, who, (0.8, 3.35), (1.85, 2.6), to(q))
        else:
            z.shape([(x + 0.45, y + 0.75), (x + 1.15, y + 0.75), (x + 1.3, y + 1.95), (x + 0.3, y + 1.95)], "#FCEBAE", "#8A6A1E", 1.4)
            z.shape([(x + 0.47, y + 0.79), (x + 1.13, y + 0.79), (x + 1.2, y + 1.25), (x + 0.4, y + 1.25)], _s1.WATER, None)
            p = Art(c, (x + 2.6, y + 2.5), 0.5, turn=-12)
            pipette(p)
            q = p.T([(0, 2.6)])[0]
            ball(z, (x + 2.6, y + 1.85), 0.13)
            arm(g, who, (-0.72, 3.5), (-1.6, 3.1), to(q))
        v = _s1.PEOPLE[who]
        z.dot(q, 0.27, v["skin"], INK, 1.1)
        number(c, (x + 0.5, b[3] - 0.5), k + 1)
