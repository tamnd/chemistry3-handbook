"""P1, Chapter 4, fig:nuc-two-atoms-in-the-beam. The same seven particles through a ball of charge and through an atom with a
point of charge, and the middle of that atom enlarged. Each path in it is computed step by step from the push k/r^2."""

import math

from _p1_04 import CELL, NEAR, NEG, POS, dots_in_circle

from chb.figlib import BACK, FULL, figure, tint

MISS = (-150, -110, -75, -45, -24, -9, 3, 16, 34, 60, 92, 130)       # fm, how far the first straight line passes the centre


def path(p):
    """The places (in fm) and the turn in degrees. Velocity 1 is the speed far away, so the pull is NEAR/2 times r/r^3."""
    x, y, u, v, far, places = -20000.0, float(p), 1.0, 0.0, 20000.0, []
    while x * u + y * v < 0 or math.hypot(x, y) < far:
        r = math.hypot(x, y)
        t = 0.01 * r
        k = NEAR / 2 / r ** 3
        u, v = u + k * x * t / 2, v + k * y * t / 2
        x, y = x + u * t, y + v * t
        k = NEAR / 2 / math.hypot(x, y) ** 3
        u, v = u + k * x * t / 2, v + k * y * t / 2
        places.append((x, y))
    return places, math.degrees(math.atan2(v, u))


PATHS = []
for p in MISS:
    q, turn = path(p)
    # the formula of Rutherford: tan(turn/2) = NEAR/(2p)
    assert abs(turn - math.degrees(2 * math.atan(NEAR / (2 * p)))) < 2, (p, turn)
    PATHS.append([(x / 100, y / 100) for x, y in q])
assert sum(p[-1][0] < 0 for p in PATHS) == 2
VIEW = 3.0                      # hundreds of fm, half of the width of the picture on the right
WIDTH = 1.45                    # radii of the atom, half of the width of the two pictures on the left
assert round(WIDTH * CELL * 500 / (VIEW * 100), -1) == 620


@figure("p1-04-two-atoms-in-the-beam", size=(FULL, 2.35), panels=3, share=False, kind="particles",
        alt="Three pictures. Left, an atom as a ball of spread positive charge with electrons in it: seven alpha particles "
            "cross it on straight lines. Middle, an atom with all its positive charge in a point: seven particles cross it "
            "on straight lines too. Right, the middle of the second atom 620 times larger: twelve paths bend away "
            "from the centre, and two of the twelve turn back.")
def two_atoms(a, b, d):
    for c, spread in ((a, True), (b, False)):
        c.view(-WIDTH, WIDTH, -1.3, 1.3)
        c.circle((0, 0), 1.0, color="muted", width=0.6, fill=tint(POS, 0.72) if spread else tint(NEG, 0.9), layer=BACK)
        for q in dots_in_circle(26, 0.97, 5, 0.17):
            c.circle(q, 0.032, color=None, fill=NEG)
        for i in range(-3, 4):
            c.arrow((-1.42, 0.27 * i + 0.02), (1.42, 0.27 * i + 0.02), color="ink", width=0.7)
        if not spread:
            c.circle((0, 0), 0.03, color=None, fill=POS)
    d.view(-VIEW * 1.0, VIEW * 1.0, -VIEW * 0.9, VIEW * 0.9)
    d.polygon([(-VIEW, -VIEW * 0.9), (VIEW, -VIEW * 0.9), (VIEW, VIEW * 0.9), (-VIEW, VIEW * 0.9)], color=None,
              fill=tint(NEG, 0.9), layer=BACK)
    for p in PATHS:
        q = [(x, y) for x, y in p if abs(x) < VIEW and abs(y) < VIEW * 0.9]
        back = q[-1][0] < 0
        d.path(q, color=POS if back else "ink", width=1.1 if back else 0.7)
        d.arrow(q[-2], q[-1], color=POS if back else "ink", width=1.1 if back else 0.7)
    d.circle((0, 0), 0.07, color=None, fill=POS)
    d.segment((-2.7, -2.4), (-1.7, -2.4), color="ink", width=1.4)
    d.text((-2.2, -2.4), "100 fm", pos="above", gap=2, size="footnotesize")
    a.caption, b.caption, d.caption = "charge in a ball", "charge in a point", "its middle, 620 times larger"
