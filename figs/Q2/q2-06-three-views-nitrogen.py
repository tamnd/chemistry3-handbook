"""Q2, Chapter 6, fig:ens-three-views. Nitrogen in three views: a bottle, the motions of its molecules, the list of a program."""

from _q2_06 import FLY, FULL, GREY, SHAKE, SMALL, TURN, arc, figure, page, rect, spring, two, words

import random

H = 2.75


@figure("q2-06-three-views-nitrogen", size=(FULL, H), kind="three-views",
        alt="Three fields. Left: a glass bottle that looks empty and is full of air. Middle: molecules of nitrogen; one flies along an arrow, one "
            "turns about its middle, and in one the two atoms swing on a spring. Right: a sheet with three lines: mass 28.0061 u, constant of "
            "turning 1.9896 per centimetre, wave 2330 per centimetre.")
def f(c):
    page(c, H)
    # a bottle
    c.path([(0.9, 1.3), (3.2, 1.3), (3.2, 4.3), (2.45, 5.0), (2.45, 5.7), (1.65, 5.7), (1.65, 5.0), (0.9, 4.3)], closed=True, width=1.3)
    rect(c, 1.55, 5.7, 2.55, 6.05, fill=GREY, k=0.4)
    words(c, 2.05, 3.1, ["air, four", "fifths of it", "nitrogen"], size=SMALL, color=GREY)
    words(c, 2.05, 0.6, "what you see")
    # the molecules
    rect(c, 4.5, 1.3, 8.95, 6.05)
    rnd, done = random.Random(4), [(5.35, 5.05), (7.75, 4.0), (5.9, 2.35), (7.4, 5.3)]
    while len(done) < 8:
        p = (rnd.uniform(4.95, 8.5), rnd.uniform(1.7, 5.7))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 1.55 for q in done):
            done.append(p)
            two(c, *p, turn=rnd.uniform(0, 180), r=0.14, show="none")
    two(c, 5.35, 5.05, turn=25, r=0.2)
    c.arrow((5.8, 5.2), (7.0, 5.62), color=FLY, width=1.8)
    words(c, 7.1, 5.3, "flies", pos="right", color=FLY)
    two(c, 7.75, 4.0, turn=70, r=0.2)
    arc(c, 7.75, 4.0, 0.62, -20, 115, color=TURN, width=1.6)
    words(c, 7.75, 3.05, "turns", color=TURN)
    for x in (5.25, 6.55):
        c.circle((x, 2.35), 0.2, fill="white", width=1.0)
        words(c, x, 2.35, "N", size=SMALL)
    spring(c, (5.45, 2.35), (6.35, 2.35), color=SHAKE)
    words(c, 5.9, 1.75, "shakes", color=SHAKE)
    words(c, 6.72, 0.6, "what the molecules do")
    # the sheet
    rect(c, 10.0, 1.3, 13.2, 6.05, fill=GREY, k=0.94)
    for y, s, v, color in ((5.35, "mass", "28.0061 u", FLY), (3.95, "constant of turning", r"1.9896 cm$^{-1}$", TURN), (2.55, "wave", r"2330 cm$^{-1}$", SHAKE)):
        words(c, 10.2, y, s, pos="right", size=SMALL, color=GREY)
        words(c, 10.2, y - 0.5, v, pos="right", color=color)
    words(c, 11.6, 0.6, "what a program needs")
