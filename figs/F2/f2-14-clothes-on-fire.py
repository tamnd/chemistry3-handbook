"""F2, Chapter 14, fig:emg-clothes. Running, stop, drop, roll."""

import math

from _f2_14 import BAD, CLOTH, GOOD, flame, lying, person, tint, words

from chb.figlib import FULL, figure


@figure("f2-14-clothes-on-fire", size=(FULL, 2.0), kind="drawing",
        alt="Four pictures. The first is crossed out: a person runs, and the flames on the coat reach the face. Stop: the person stands still, with the arms down. Drop: the person lies on the floor with the hands over the face, and the flames go up beside the face. Roll: the person lies on the floor, a bent arrow shows the rolling, and only small flames are left.")
def clothes(c):
    c.view(0, 13.4, 0, 5.06)
    f = 0.95
    for x0, x1, head, colour in ((0.1, 2.75, "running", BAD), (3.0, 5.35, "stop", GOOD), (5.6, 9.35, "drop", GOOD), (9.6, 13.3, "roll", GOOD)):
        c.rounded_rect(x0, 0.72, x1, 4.9, 0.14, fill=tint(colour, 0.94), color=colour, width=1.0)
        c.segment((x0 + 0.1, f), (x1 - 0.1, f), width=0.8)
        words(c, (x0 + x1) / 2, 0.34, head, color=colour, size="normalsize")
    # running
    person(c, 1.55, f, 2.6, cloth=CLOTH[0], arms=[[(-0.12, 0.7), (-0.24, 0.6), (-0.16, 0.5)], [(0.12, 0.7), (0.22, 0.58), (0.3, 0.68)]], legs=0.3, lean=0.1)
    for u, v, s in ((1.4, 1.0, 1.1), (1.72, 1.15, 1.1), (1.5, 1.35, 1.0)):
        flame(c, u, f + v, s)
    for v in (2.0, 2.5, 3.0):
        c.segment((0.35, v), (0.85, v), color="muted", width=1.0)
    c.segment((0.35, 4.65), (2.5, 1.2), color=BAD, width=2.0)
    # stop
    person(c, 4.15, f, 2.6, cloth=CLOTH[0], arms=[[(-0.12, 0.7), (-0.19, 0.57), (-0.18, 0.44)], [(0.12, 0.7), (0.19, 0.57), (0.18, 0.44)]])
    flame(c, 4.0, f + 0.9, 0.8)
    flame(c, 4.35, f + 0.95, 0.7)
    # drop
    lying(c, 5.95, f, 3.0, cloth=CLOTH[0])
    for u, s in ((1.0, 0.75), (1.35, 0.95), (1.68, 0.7)):
        flame(c, 5.95 + u, f + 0.42, s)
    c.path([(7.75, f + 1.7), (7.75, f + 2.6)], color="muted", width=1.4, arrow="->")
    words(c, 7.45, 4.25, "flames go up,", size="scriptsize")
    words(c, 7.45, 3.87, "the face is beside them", size="scriptsize")
    # roll
    lying(c, 9.95, f, 3.0, cloth=CLOTH[0])
    flame(c, 11.2, f + 0.45, 0.4)
    c.path([(11.35 + 0.95 * math.cos(math.radians(t)), f + 1.35 + 0.5 * math.sin(math.radians(t))) for t in range(-20, 250, 9)], color=GOOD, width=1.8, arrow="->")
    words(c, 11.45, 4.25, "the floor keeps", size="scriptsize")
    words(c, 11.45, 3.87, "the air away", size="scriptsize")
